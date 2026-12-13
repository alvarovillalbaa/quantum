"""Integrate owner models without passing future outcomes to planners."""

import json
from concurrent.futures import ThreadPoolExecutor
from random import Random
from statistics import fmean

import auth
import control
import discovery
import grader
import laws
import links
import network
import noise
import reference
import resources
import science


def foundation(seed):
    tasks = {"QC-01": links.run, "QC-02": auth.run, "QP-01": noise.run,
             "QP-02": discovery.run}
    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs = {k: pool.submit(fn, seed) for k, fn in tasks.items()}
        outputs = {k: task.result() for k, task in jobs.items()}
    outputs["QC-01"]["comparison"] = reference.compare()
    errors = [abs(noise.correlation(theta, rho, k) - grader.physics(theta, rho, k))
              for theta in (0, 0.1, 0.32) for rho in (-0.8, 0, 0.55, 1)
              for k in range(1, 7)]
    if max(errors) > 1e-12:
        raise ValueError("independent optical reference disagrees")
    outputs["evaluation"] = {"reference_cases": len(errors), "max_diff": max(errors)}
    return outputs


def catalogue():
    rows = json.loads(reference.SOURCE.read_bytes())["rows"]
    grid = {g: [(e, loss, bits) for gb, e, loss, bits in rows if g == gb]
            for g in (4, 8, 16)}
    for group in zip(*grid.values(), strict=True):
        if max(x[0] for x in group) - min(x[0] for x in group) > 1e-5:
            raise ValueError("pass geometries do not match")
    return grid


def episodes(cfg, seed, n, family, grid):
    """Four independent contact opportunities per episode, one terminal each."""
    cases, worlds = [], []
    for i in range(n):
        rng = Random(f"world/{seed}/{i}")
        condition = rng.choice(("deferred", "fast", "tight"))
        rate = 1_000_000 if condition == "fast" else 100_000
        # Reserve entire geometries for each new simulation family.
        indices = {"telegraph": range(0, 40, 2), "renewal": range(1, 40, 4),
                   "variable": range(3, 40, 4)}[family]
        world = []
        for t in range(cfg["passes"]):
            row = []
            common = rng.random()
            for s in range(cfg["stations"]):
                j = rng.choice(indices)
                p = rng.uniform(0.25, 0.95)
                clear = (common if family == "renewal" else rng.random()) < p
                slack = rng.uniform(20, 900) if condition != "deferred" else 2000
                row.append((j, p, clear, slack, rate))
                # Effective pilot observation probability for a separate beacon.
                # This is deliberately not the transmission of a single signal.
                efficiency = 0.15 + 0.8 * (grid[8][j][0] / 90) ** 2
                cases.append(dict(id=f"{i}-{t}-{s}", efficiency=efficiency,
                                  theta=rng.uniform(0.08, 0.32),
                                  rho=rng.choice([0, 0.5, 0.75, 0.86, 0.95, 0.99]),
                                  family=family, slots=cfg["slots"], pilots=cfg["pilots"]))
            world.append(row)
        worlds.append((condition, world))
    return cases, worlds


def matrices(grid, world, residuals, cfg, *, gb=8, rate_factor=1, cpu_ms=0):
    """Published pass outcomes or, separately, a pilot-debited proxy experiment."""
    forecasts, observed = [], []
    for t, row in enumerate(world):
        f, y = [], []
        for station, (j, p, clear, slack, rate) in enumerate(row):
            _, loss, bits = grid[gb][j]
            actual = bits
            if residuals is not None:
                # The scheduler gets a fixed nominal forecast, never the realized
                # residual of the yet-to-be-chosen calibration experiment.
                duration = links.buffer_seconds(gb) * (1 - cfg["pilots"] / cfg["slots"])
                bits = links.yield_bits(duration, loss, 0.04)
                index = t * cfg["stations"] + station
                actual = links.yield_bits(duration, loss, residuals[index])
            f.append(dict(bits=bits, p=p, slack=slack,
                          delay=auth.delay_ms(rate * rate_factor) + cpu_ms))
            y.append(actual if clear else 0)
        forecasts.append(f)
        observed.append(y)
    return forecasts, network.released(forecasts, observed)


def variants():
    return {f"h{h}-w{w}": {"horizon": h, "weather_weight": w}
            for h in (1, 2, 3) for w in (0, 0.5, 1, 2)}


def means(rows):
    return {key: fmean(r[key] for r in rows) for key in rows[0]}


def batch(cfg, phase, seed, n, angle, cpu_ms, frozen=None):
    grid = catalogue()
    family = cfg["splits"][phase]
    cases, worlds = episodes(cfg, seed, n, family, grid)
    development = frozen is None
    if development:
        policies = ["none"] + cfg["fixed"] + cfg["adaptive"]
        plans = variants()
    else:
        policies = [frozen["fixed"], frozen["adaptive"]]
        plans = {frozen["plan"]: variants()[frozen["plan"]]}
    controls = control.run(seed, cases, policies, angle_rad=angle)
    if len(controls) != len(cases):
        raise ValueError("incomplete controls")
    k = cfg["passes"] * cfg["stations"]
    paired = [means(controls[i:i+k]) for i in range(0, len(cases), k)]
    if development:
        scores = means(paired)
        fixed = min(cfg["fixed"], key=scores.get)
        adaptive = min(cfg["adaptive"], key=scores.get)
    else:
        fixed, adaptive = frozen["fixed"], frozen["adaptive"]
    reports, costs, sched, comparisons = [], [], [], []
    demand = cfg["demands"]
    for i, (condition, world) in enumerate(worlds):
        forecasts, observed = matrices(grid, world, None, cfg)
        oracle = grader.oracle(observed, demand)
        trial = {key: network.serve(forecasts, observed, demand, **plan)
                 for key, plan in plans.items()}
        if max(trial.values()) > oracle + 1e-12:
            raise ValueError("exceeded exhaustive service bound")
        sched.append(trial)
        comparisons.append((forecasts, observed, oracle))
    # Pick from development simulations only. Both arms share the planner.
    service = means(sched)
    chosen = max(service, key=service.get) if development else frozen["plan"]
    settings = plans[chosen]
    for i, (condition, world) in enumerate(worlds):
        forecasts, observed, oracle = comparisons[i]
        baseline = network.serve(forecasts, observed, demand, aware=False, **settings)
        aware = sched[i][chosen]
        if condition == "deferred" and baseline != aware:
            raise ValueError("violated slack control")
        reports.append(dict(condition=condition, aware=aware, blind=baseline, oracle=oracle,
                            greedy=network.serve(forecasts, observed, demand)))
        if development:
            def counterfactual(errors=None, **options):
                f, y = matrices(grid, world, errors, cfg, **options)
                return network.serve(f, y, demand, **settings)
            row = dict(condition=condition, base=aware,
                       memory=counterfactual(gb=16), bandwidth=counterfactual(rate_factor=10),
                       desktop=counterfactual(cpu_ms=cpu_ms))
            for p in (fixed, adaptive, "none"):
                row["proxy_" + p] = counterfactual([r[p] for r in controls[i*k:(i+1)*k]])
            costs.append(row)
    diffs = {"control": [r[fixed] - r[adaptive] for r in paired],
             "network": [r["aware"] - r["blind"] for r in reports]}
    overview = dict(n=n, family=family, fixed=fixed, adaptive=adaptive, plan=chosen,
                    error=means(paired), service=service,
                    by_condition={c: means([{k: v for k, v in r.items() if k != "condition"}
                                            for r in reports if r["condition"] == c])
                                  for c in sorted({r["condition"] for r in reports})})
    out = {"QP-03": {"episode_error": paired}, "QC-03": {"episodes": reports},
           "summary": overview}
    if development:
        out["QP-04"] = laws.run(cases, controls)
        out["QC-04"] = {"investments": resources.run(costs),
                        "sensitivity": means([{k: v for k, v in r.items() if k != "condition"}
                                              for r in costs])}
        out["H-01"] = science.run(seed, sched)
        out["evaluation"] = {"planned_n": {claim: grader.size(d, cfg["targets"][claim])
                                            for claim, d in diffs.items()}}
    else:
        out["evaluation"] = grader.assess(diffs)
    return out
