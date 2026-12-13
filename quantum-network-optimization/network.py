"""Online planning for a single optical terminal. All service is in bits."""

from itertools import product
from math import isfinite


def choose(window, remaining, *, aware=True, weather_weight=1.0):
    """Choose one station from forecasts only. Enumerate a short planning horizon.

    Reduce remaining demand by expected service for later decisions in this
    forecast. Replan on actual service after each observation. Ties go to the
    first station in the input ordering.
    """
    if not window or not remaining or len(remaining) ** len(window) > 1024:
        raise ValueError("empty or oversized search")
    if not isfinite(weather_weight) or weather_weight < 0:
        raise ValueError("invalid weather weight")
    options = []
    for row in window:
        if len(row) != len(remaining):
            raise ValueError("incomplete forecasts")
        choices = []
        for f in row:
            if not (0 <= f["p"] <= 1 and f["bits"] >= 0 and
                    f["delay"] >= 0 and isfinite(f["slack"])):
                raise ValueError("invalid forecast")
            feasible = f["slack"] >= (f["delay"] if aware else 0)
            choices.append((f["bits"] if feasible else 0, f["p"] ** weather_weight))
        options.append(choices)
    best = -1
    for route in product(range(len(remaining)), repeat=len(window)):
        backlog = remaining.copy()
        value = 0.0
        for row, station in zip(options, route):
            bits, probability = row[station]
            expected = probability * min(backlog[station], bits)
            backlog[station] -= expected
            value += expected
        if value > best:
            best, first = value, route[0]
    return first


def released(forecasts, observed):
    """Full authentication is mandatory, including for the delay-blind planner."""
    return [[bits if f["slack"] >= f["delay"] else 0
             for f, bits in zip(row, actual, strict=True)]
            for row, actual in zip(forecasts, observed, strict=True)]


def serve(forecasts, available, demands, *, horizon=1, aware=True, weather_weight=1.0):
    if type(horizon) is not int or horizon < 1 or any(d <= 0 for d in demands):
        raise ValueError("invalid horizon or demand")
    remaining = list(demands)
    for t, actual in enumerate(available):
        if len(actual) != len(demands) or any(b < 0 for b in actual):
            raise ValueError("invalid observations")
        station = choose(forecasts[t:t + horizon], remaining, aware=aware,
                         weather_weight=weather_weight)
        remaining[station] = max(0, remaining[station] - actual[station])
    if not forecasts or len(available) != len(forecasts):
        raise ValueError("incomplete schedule")
    return (sum(demands) - sum(remaining)) / sum(demands)
