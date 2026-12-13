"""Foreground-only campaign. Source changes require a successor study."""

import argparse
import fcntl
import json
import os
import secrets
import sys
import time
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
CFG = json.loads((ROOT / "protocol.json").read_bytes())
PROJECTS = json.loads((ROOT / "research-workspace.json").read_bytes())["projects"]
PATHS = {p["id"]: ROOT / p["path"] for p in PROJECTS}
PATHS["evaluation"] = ROOT / "evaluation"
sys.path[:0] = [str(d) for d in PATHS.values()]
import study

PHASES = ("foundation", "pilot", "search", "freeze", "confirm", "replicate")
BASE = Path("docs/results") / CFG["id"]
INDEX = ROOT / BASE


def encode(data):
    return (json.dumps(data, sort_keys=True, separators=(",", ":"), allow_nan=False)
            + "\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def read(path):
    raw = path.read_bytes()
    obj = json.loads(raw)
    if encode(obj) != raw:
        raise ValueError(f"noncanonical or duplicate data in {path}")
    return obj


def seal(path, obj):
    """Publish complete files atomically, accepting only identical retries."""
    raw = encode(obj)
    if len(raw) > 1024**2:
        raise ValueError("artifact exceeds 1 MiB")
    if path.exists():
        if path.read_bytes() != raw:
            raise ValueError(f"refusing to change prior result {path}")
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}-{secrets.token_hex(8)}")
    with tmp.open("xb") as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    try:
        os.link(tmp, path)
    finally:
        tmp.unlink()


def observation(path):
    data = path.read_bytes()
    return dict(uri=path.relative_to(ROOT).as_posix(), sha256=digest(data), size_bytes=len(data))


def sources():
    files = [ROOT / f for f in ("research-workspace.json", "protocol.json", "scripts/study.py",
                                 "scripts/lab.py", "docs/hypotheses/optics-v1.md",
                                 "evaluation/grader.py", "satellite-quantum-links/reference.py",
                                 "satellite-quantum-links/fig5a.json")]
    files.extend(ROOT / p["path"] / (p["module"] + ".py") for p in PROJECTS)
    return [observation(f) for f in files]


def index(phase):
    return INDEX / f"{phase}.json"


def output_path(phase, owner):
    return PATHS[owner] / BASE / f"{phase}.json"


def binding(phase, seed):
    observations = sources()
    code = digest(encode(observations))
    for prior in PHASES[:PHASES.index(phase)]:
        observations.append(observation(index(prior)))
        for key in sorted(read(index(prior))["artifacts"]):
            observations.append(observation(output_path(prior, key)))
    record = dict(schema_version=1, experiment_id=CFG["id"] + "-" + phase,
                  kind="quantum-simulation", objective=CFG["purpose"], code_ref=code,
                  seed=seed, resources=dict(device="cpu", gpus=0),
                  inputs=[dict(uri=x["uri"], sha256=x["sha256"]) for x in observations])
    lock = dict(schema="experiment-kit.input-lock/v1",
                record_sha256=digest(encode(record)), inputs=observations)
    return {"record": record, "input_lock": lock}


def validate_measurement(m):
    if (m["signature_bytes"] != 3309 or m["samples"] != 9 or not m["roundtrip"]
            or not m["wrong_message_rejected"] or m["algorithm"] != "ML-DSA-65"):
        raise ValueError("measurement controls failed")
    for kind in ("sign", "verify"):
        times = m[f"cli_{kind}_ms"]
        if len(times) != 9 or min(times) <= 0 or median(times) != m[kind + "_ms"]:
            raise ValueError("inconsistent time record")


def calculate(phase, seed, prior, measured=None):
    if phase == "foundation":
        out = study.foundation(seed)
        if measured is None:
            measured = study.auth.measure()
        validate_measurement(measured)
        out["QC-02"]["local"] = measured
        return out
    if phase == "freeze":
        search = prior["search"]
        chosen = {key: search["summary"][key] for key in ("fixed", "adaptive", "plan")}
        requested = max(search["evaluation"]["planned_n"].values())
        return {"evaluation": dict(chosen, requested=requested, n=min(requested, CFG["confirm_cap"]),
                                   capped=requested > CFG["confirm_cap"])}
    first = prior["foundation"]
    m = first["QC-02"]["local"]
    angle = first["QP-02"]["best_product"]["angle_rad"]
    frozen = prior.get("freeze", {}).get("evaluation")
    n = frozen["n"] if frozen else CFG[phase + "_n"]
    return study.batch(CFG, phase, seed, n, angle, 2 * (m["sign_ms"] + m["verify_ms"]), frozen)


def verify(replay=False):
    prior = {}
    seeds = set()
    for phase in PHASES:
        if not index(phase).exists():
            continue
        if len(prior) != PHASES.index(phase):
            raise ValueError("phase gap")
        entry = read(index(phase))
        seed = entry["binding"]["record"]["seed"]
        if seed in seeds or type(seed) is not int or seed < 0:
            raise ValueError("invalid or reused seed")
        if phase in ("pilot", "search") and seed != CFG[phase + "_seed"]:
            raise ValueError("unregistered development seed")
        seeds.add(seed)
        request = read(INDEX / (phase + ".request.json"))
        if request != entry["binding"] or request != binding(phase, seed):
            raise ValueError(f"source, request or input changed at {phase}")
        out = {}
        for owner, expected in entry["artifacts"].items():
            file = output_path(phase, owner)
            if observation(file) != expected:
                raise ValueError(f"corrupted {owner} result")
            out[owner] = read(file)
        if "summary" in entry:
            out["summary"] = entry["summary"]
        if replay:
            m = out["QC-02"]["local"] if phase == "foundation" else None
            if encode(calculate(phase, seed, prior, m)) != encode(out):
                raise ValueError(f"replay mismatch at {phase}")
        prior[phase] = out
    return prior


def execute(phase, prior):
    request = INDEX / (phase + ".request.json")
    if request.exists():
        seed = read(request)["record"]["seed"]
    else:
        seed = CFG.get(phase + "_seed", secrets.randbits(62))
    reserved = binding(phase, seed)
    seal(request, reserved)
    begin = time.monotonic()
    stamp = datetime.now(timezone.utc).isoformat()
    try:
        measured = None
        if phase == "foundation" and output_path(phase, "QC-02").exists():
            measured = read(output_path(phase, "QC-02"))["local"]
        out = calculate(phase, seed, prior, measured)
        if reserved != binding(phase, seed):
            raise ValueError("inputs changed during experiment")
        receipt = {"binding": reserved, "artifacts": {}, "started_utc": stamp,
                   "python": sys.version.split()[0], "paid_usd": 0}
        for owner, obj in out.items():
            if owner == "summary":
                receipt["summary"] = obj
                continue
            path = output_path(phase, owner)
            seal(path, obj)
            receipt["artifacts"][owner] = observation(path)
        receipt["elapsed_s"] = time.monotonic() - begin
        seal(index(phase), receipt)
    except BaseException as e:
        seal(INDEX / f"{phase}.failure-{time.time_ns()}.json",
             dict(error=type(e).__name__, started_utc=stamp, elapsed_s=time.monotonic()-begin,
                  request_sha256=digest(encode(reserved))))
        raise
    print(phase, receipt["elapsed_s"], "s", out.get("evaluation", {}), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["status", "verify", "resume", "step"])
    parser.add_argument("--through", choices=PHASES, default="replicate")
    args = parser.parse_args()
    # Lock on the coordinator script, avoiding an extra lock file.
    with Path(__file__).open("rb") as lockfile:
        fcntl.flock(lockfile, fcntl.LOCK_EX | fcntl.LOCK_NB)
        done = verify(args.command == "verify")
        for phase in PHASES[len(done):]:
            if args.command in ("status", "verify") or PHASES.index(phase) > PHASES.index(args.through):
                break
            execute(phase, done)
            done = verify()
            if args.command == "step":
                break
        print("checked", list(done), "remaining", list(PHASES[len(done):]))


if __name__ == "__main__":
    main()
