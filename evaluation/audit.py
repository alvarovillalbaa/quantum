"""Read-only optics-v1 replay from recorded seeds, without any lab imports."""

import hashlib
import json
import math
import random
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def read(uri, references):
    raw = (ROOT / uri).read_bytes()
    ref = references[uri]
    require(len(raw) == ref["size_bytes"] and hashlib.sha256(raw).hexdigest() == ref["sha256"],
            f"evidence mismatch {uri}")
    return json.loads(raw)


def matrix(seed, index, shared, bits, counts):
    rng = random.Random(f"world/{seed}/{index}")
    regime = rng.choice(("deferred", "fast", "tight"))
    rate = 1_000_000 if regime == "fast" else 100_000
    result = []
    for _ in range(4):
        cloud = rng.random()
        row = []
        for _ in range(3):
            geometry = 4 * rng.randrange(10) + (1 if shared else 3)
            chance = rng.uniform(0.25, 0.95)
            clear = (cloud if shared else rng.random()) < chance
            slack_ms = 2000 if regime == "deferred" else rng.uniform(20, 900)
            # Consume the co-generated photonic angle and persistence draws.
            rng.random()
            rng.randrange(6)
            on_time = slack_ms * rate >= 1000 * 8 * 2 * 3309
            if clear and bits[geometry] > 0:
                counts["released" if on_time else "missed"] += 1
            row.append(bits[geometry] if clear and on_time else 0)
        result.append(row)
    return regime, result


def attainable(rows, demand):
    # Dynamic programming over distinct remaining-demand vectors.
    states = {tuple(demand)}
    for row in rows:
        following = set()
        for state in states:
            for i, capacity in enumerate(row):
                residual = list(state)
                residual[i] = max(0, residual[i] - capacity)
                following.add(tuple(residual))
        states = following
    total = sum(demand)
    return {(total - sum(state)) / total for state in states}


def cohort(phase, seen, matrices):
    name = f"docs/results/optics-v1/{phase}.json"
    manifest = json.loads((ROOT / name).read_bytes())
    refs = {r["uri"]: r for r in manifest["binding"]["input_lock"]["inputs"]}
    refs.update({r["uri"]: r for r in manifest["artifacts"].values()})
    cfg = read("protocol.json", refs)
    freeze = read("evaluation/docs/results/optics-v1/freeze.json", refs)
    bits = [r[3] for r in read("satellite-quantum-links/fig5a.json", refs)["rows"] if r[0] == 8]
    scores = read(f"evaluation/{name}", refs)
    network = read(f"quantum-network-optimization/{name}", refs)["episodes"]
    control = read(f"adaptive-quantum-control/{name}", refs)["episode_error"]
    seed = manifest["binding"]["record"]["seed"]
    require(seed not in seen | {cfg["pilot_seed"], cfg["search_seed"]}, "reused seed")
    seen.add(seed)
    shared = phase == "confirm"
    require(cfg["splits"][phase] == ("renewal" if shared else "variable"), "wrong split")
    require((cfg["passes"], cfg["stations"], len(bits)) == (4, 3, 40), "wrong geometry")
    require(len(network) == len(control) == freeze["n"] == 64, "wrong sample size")
    counts = Counter()
    for i, episode in enumerate(network):
        condition, rows = matrix(seed, i, shared, bits, counts)
        matrices.append(rows)
        feasible = attainable(rows, cfg["demands"])
        require(condition == episode["condition"], "regime mismatch")
        require(episode["oracle"] == max(feasible), f"{phase} oracle {i}")
        for policy in ("aware", "blind", "greedy"):
            require(episode[policy] in feasible, f"{phase} infeasible {policy} {i}")
        if condition == "deferred":
            require(episode["aware"] == episode["blind"], "deferred control mismatch")
    require(counts["released"] and counts["missed"], "missing deadline contrast")
    groups = {"control": [r[freeze["fixed"]] - r[freeze["adaptive"]] for r in control],
              "network": [r["aware"] - r["blind"] for r in network]}
    result = {"oracles": len(network), "clear_positive_opportunities": counts}
    for key, values in groups.items():
        effect = math.fsum(values) / len(values)
        score = scores[key]
        require(score["n"] == len(values) and score["nonzero"] == sum(x != 0 for x in values)
                and abs(effect - score["mean"]) < 1e-14, f"{key} paired evidence")
        result[key] = effect
    return result


if __name__ == "__main__":
    seen, matrices = set(), []
    report = {phase: cohort(phase, seen, matrices) for phase in ("confirm", "replicate")}
    payload = json.dumps(matrices, separators=(",", ":")).encode()
    report["matrices_sha256"] = hashlib.sha256(payload).hexdigest()
    print(json.dumps(report, sort_keys=True, allow_nan=False))
