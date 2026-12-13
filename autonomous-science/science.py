"""Offline search-strategy ablations. These agents only query a score table."""

from random import Random
from statistics import mean


def run(seed, rows):
    """Each policy gets 12 evaluations, six per specialist, across two contexts.

    Each context uses a disjoint development cohort. The two decision rules
    may agree by chance. The validation partition never influences selection.
    """
    if len(rows) < 24:
        raise ValueError("need at least 24 episodes")
    names = sorted(rows[0])
    if len(names) < 6 or any(sorted(r) != names for r in rows):
        raise ValueError("incomplete candidate table")
    rng = Random(seed)
    train = rows[:len(rows) * 2 // 3]
    holdout = rows[len(train):]
    contexts = [train[::2], train[1::2]]

    def score(name, cohort):
        return mean(row[name] for row in cohort)

    # Results are cached, but each logical observation is charged per context.
    table = [{n: score(n, c) for n in names} for c in contexts]
    validation = {n: score(n, holdout) for n in names}
    trials = []
    for _ in range(24):
        left = rng.sample(names, 6)
        right = rng.sample(names, 6)
        top = max(left, key=table[0].get)
        # Isolated researchers each choose locally. Use a preassigned leader.
        independent = [top, max(right, key=table[1].get)][len(trials) % 2]
        # Hand off one proposal for remeasurement in a second context.
        shared = [top] + [n for n in right if n != top][:5]
        cooperative = max(shared, key=table[1].get)
        # Two competing researchers challenge three proposals from each side.
        pool = left[:3] + [n for n in right if n not in left[:3]][:3]
        competing = max(pool, key=lambda n: min(t[n] for t in table))
        central = max(left, key=lambda n: sum(t[n] for t in table))
        trials.append({"independent": independent, "cooperative": cooperative,
                       "competing": competing, "centralized": central})
    return {"validation_n": len(holdout), "trials": len(trials),
            "context_queries_per_trial_per_strategy": 12,
            "mean_validation_service": {
                k: mean(validation[r[k]] for r in trials) for k in trials[0]},
            "selected": trials}
