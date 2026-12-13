"""Exact expected delivery in the v1 scheduler's small finite-state model."""

from functools import cache

from network import choose


def compare(rows, demands, inverted=False):
    """Evaluate the policy tree without leaking realized weather to any policy."""
    if len(rows) > 4 or len(demands) > 3 or not rows or min(demands) <= 0:
        raise ValueError("expected at most four passes and three stations")
    if any(len(row) != len(demands) for row in rows):
        raise ValueError("incomplete opportunity grid")
    # Expected value assumes independent opportunities over time. One station
    # per slot means contemporaneous cross-station correlation integrates out.
    @cache
    def value(t, remaining, policy):
        if t == len(rows):
            return 0
        if policy == "optimal":
            return max(action(t, remaining, s, policy, False) for s in range(len(demands)))
        if policy == "exact":
            station = max(range(len(demands)),
                          key=lambda s: action(t, remaining, s, "optimal", False))
        elif policy == "frozen":
            station = choose(rows[t:t+3], list(remaining), weather_weight=2)
        else:
            station = choose(rows[t:t+1], list(remaining))
        return action(t, remaining, station, policy, inverted)

    def action(t, remaining, station, policy, flip):
        f = rows[t][station]
        p = 1 - f["p"] if flip else f["p"]
        bits = min(remaining[station], f["bits"]) if f["slack"] >= f["delay"] else 0
        success = list(remaining)
        success[station] -= bits
        return (p * (bits + value(t+1, tuple(success), policy))
                + (1-p) * value(t+1, remaining, policy))

    result = {k: value(0, tuple(demands), k) / sum(demands)
              for k in ("greedy", "frozen", "exact")}
    value.cache_clear()
    return result
