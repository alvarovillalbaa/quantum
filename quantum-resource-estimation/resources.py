"""Matched hypothetical investment comparisons on precomputed service fractions."""

from statistics import mean


def rank(rows, costs):
    if not rows or not costs or any(c <= 0 for c in costs.values()):
        raise ValueError("need paired outcomes and positive cost weights")
    gains = {key: mean(r[key] - r["base"] for r in rows) / cost
             for key, cost in costs.items()}
    return {"n": len(rows), "gains": gains,
            "choice": max({"keep": 0.0, **gains}, key=lambda k: gains.get(k, 0.0))}


def run(rows):
    results = {}
    for condition in ["all"] + sorted({r["condition"] for r in rows}):
        matched = [r for r in rows if condition == "all" or r["condition"] == condition]
        results[condition] = {
            "equal": rank(matched, {"memory": 1, "bandwidth": 1}),
            "costly_memory": rank(matched, {"memory": 4, "bandwidth": 1}),
        }
    return results
