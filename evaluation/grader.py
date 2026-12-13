"""Independent reference calculations and paired evaluation for the first campaign."""

from itertools import product
from math import ceil, cos, erfc, fsum, isfinite, sin, sqrt
from statistics import NormalDist, mean, stdev


def _finite(value):
    return type(value) in (float, int) and isfinite(value)


def _diagonal_expectation(angle):
    """Measure a horizontal qubit rotated through angle in the D/A basis."""
    jones = ((cos(angle), -sin(angle)), (sin(angle), cos(angle)))
    horizontal = (1, 0)
    h, v = (sum(x * y for x, y in zip(row, horizontal)) for row in jones)
    diagonal = ((h + v) / sqrt(2)) ** 2
    antidiagonal = ((h - v) / sqrt(2)) ** 2
    return diagonal - antidiagonal


def physics(theta, rho, lag):
    """Average two conditional Born means over all short hidden sign paths."""
    if not (_finite(theta) and _finite(rho) and -1 <= rho <= 1):
        raise ValueError("finite angle and correlation in [-1, 1] required")
    if type(lag) is not int or not 1 <= lag <= 6:
        raise ValueError("lag must be an integer from 1 to 6")
    signs = (-1, 1)
    expectation = {s: _diagonal_expectation(s * theta) for s in signs}
    weighted = []
    for path in product(signs, repeat=lag + 1):
        probability = 0.5
        for left, right in zip(path, path[1:]):
            probability *= (1 + rho) / 2 if left == right else (1 - rho) / 2
        weighted.append(probability * expectation[path[0]] * expectation[path[-1]])
    return fsum(weighted)


def oracle(rows, demands):
    """Maximum service with complete knowledge of realized station capacities."""
    if not demands or any(type(d) is not int or d <= 0 for d in demands):
        raise ValueError("positive integral station demands required")
    choices = range(len(demands))
    for row in rows:
        if len(row) != len(demands) or any(type(b) is not int or b < 0 for b in row):
            raise ValueError("one nonnegative integer bit count required per station")
    if len(demands) ** len(rows) > 1_000_000:
        raise ValueError("exact oracle limited to one million schedules")
    best = 0
    for schedule in product(choices, repeat=len(rows)):
        delivered = [0] * len(demands)
        for row, station in zip(rows, schedule):
            delivered[station] += row[station]
        best = max(best, sum(min(x, d) for x, d in zip(delivered, demands)))
    return best / sum(demands)


def _validate(diffs):
    if not isinstance(diffs, (list, tuple)) or len(diffs) < 2:
        raise ValueError("at least two paired episodes required")
    if not all(_finite(value) for value in diffs):
        raise ValueError("nonfinite or nonnumeric improvement")


def size(diffs, delta):
    """Normal-approximation planning with the more stringent Holm cutoff."""
    _validate(diffs)
    if not _finite(delta) or delta <= 0:
        raise ValueError("positive finite target effect required")
    z = NormalDist().inv_cdf
    return max(64, ceil(((z(1 - 0.025 / 2) + z(0.80)) * stdev(diffs) / delta) ** 2))


def _paired(diffs):
    _validate(diffs)
    n = len(diffs)
    nonzero = sum(value != 0 for value in diffs)
    effect = mean(diffs)
    se = stdev(diffs) / sqrt(n)
    outcome = {"n": n, "nonzero": nonzero, "mean": effect}
    if n < 64 or nonzero < 10 or se == 0:
        return dict(outcome, ci95=None, p=1.0, verdict="insufficient")
    half_width = NormalDist().inv_cdf(0.975) * se
    # erfc avoids cancellation in the two-sided normal tail.
    p = erfc(abs(effect) / (sqrt(2) * se))
    return dict(outcome, ci95=[effect - half_width, effect + half_width],
                p=p, verdict="inconclusive")


def assess(groups):
    """Grade exactly two families of episode differences, positive favoring candidate."""
    if not isinstance(groups, dict) or len(groups) != 2 or not all(
        isinstance(k, str) and k.strip() for k in groups
    ):
        raise ValueError("two named claims required")
    results = {claim: _paired(sample) for claim, sample in groups.items()}
    adjusted = 0.0
    for rank, record in enumerate(sorted(results.values(), key=lambda r: r["p"])):
        adjusted = max(adjusted, min(1.0, (2 - rank) * record["p"]))
        record["p_holm"] = adjusted
        if adjusted <= 0.05:
            record["verdict"] = "improved" if record["mean"] > 0 else "worsened"
    return results
