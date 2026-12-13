"""Frozen descriptive follow-ups. Save each independent batch once."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from statistics import fmean

import lab
import bellman
import crossover
import study


def schedules(family, seed):
    grid = study.catalogue()
    _, worlds = study.episodes(lab.CFG, seed, 256, family, grid)
    result = {}
    for inverted in (False, True):
        # The second run evaluates a fixed, misspecified policy.
        rows = []
        for _, world in worlds:
            forecasts, _ = study.matrices(grid, world, None, lab.CFG)
            row = bellman.compare(forecasts, lab.CFG["demands"], inverted)
            if not inverted and row["exact"] + 1e-12 < max(row.values()):
                raise ValueError("exact expectation below alternative")
            rows.append(row)
        result["inverted" if inverted else "matched"] = {
            "mean": study.means(rows), "episodes": len(rows),
            "mean_vs_greedy": fmean(r["exact"] - r["greedy"] for r in rows),
            "beats_greedy": sum(r["exact"] > r["greedy"] + 1e-12 for r in rows),
            "worse_than_greedy": sum(r["exact"] < r["greedy"] - 1e-12 for r in rows)}
    return {"seed": seed, "family": family, **result}


def run(verify):
    prior = lab.verify()
    if len(prior) != len(lab.PHASES) or prior["freeze"]["evaluation"]["plan"] != "h3-w2":
        raise ValueError("requires complete v1 and its frozen comparison")
    source = [lab.observation(lab.ROOT / path) for path in
              ("scripts/followup.py", "docs/hypotheses/optics-v2.md",
               "quantum-network-optimization/bellman.py",
               "quantum-experiment-discovery/crossover.py")]
    source.append(lab.observation(lab.index("replicate")))
    base = lab.BASE.parent / "optics-v2"

    def checkpoint(owner, name, fn, *args):
        path = lab.PATHS[owner] / base / (name + ".json")
        if verify or not path.exists():
            record = {"inputs": source, "result": fn(*args)}
            if verify:
                if lab.encode(record) != path.read_bytes():
                    raise ValueError(f"{name} replay failed")
            else:
                lab.seal(path, record)
        if lab.read(path)["inputs"] != source:
            raise ValueError("new source requires new study")
        return lab.observation(path)

    with ThreadPoolExecutor(max_workers=2) as pool:
        optical = pool.submit(checkpoint, "QP-02", "crossover", crossover.run)
        cases = [checkpoint("QC-03", family, schedules, family, 510131+i)
                 for i, family in enumerate(("telegraph", "renewal", "variable"))]
    manifest = {"inputs": source, "outputs": [optical.result(), *cases]}
    index = lab.ROOT / base / "summary.json"
    if verify:
        if index.read_bytes() != lab.encode(manifest):
            raise ValueError("manifest mismatch")
    else:
        lab.seal(index, manifest)
    print("verified" if verify else "completed", len(cases)+1, "follow-up batches")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true")
    run(parser.parse_args().verify)
