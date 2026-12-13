"""Causal pilot allocation and binary Bayesian polarization correction."""

import math
import random

from noise import trajectory


POLICIES = ("none", "periodic", "front", "adaptive", "burst")


def _validate(case):
    slots, pilots = case["slots"], case["pilots"]
    if type(slots) is not int or type(pilots) is not int or not 0 <= pilots < slots:
        raise ValueError("budget must include at least one data slot")
    if not (0 <= case["rho"] <= 1 and 0 <= case["efficiency"] <= 1
            and 0 <= case["theta"] < math.pi / 4):
        raise ValueError("invalid pilot model")


def _tape(seed, case):
    """Address all random draws by case and slot, even if a policy skips a pilot."""
    rng = random.Random(f"{seed}:{case['id']}")
    signs = trajectory(rng, case["rho"], case["slots"], case.get("family", "telegraph"))
    return [(sign, rng.random(), rng.random()) for sign in signs]


def _pilot(policy, t, used, slots, pilots, prior, reference):
    if used == pilots:
        return False
    if policy == "front" or slots - t == pilots - used:
        return True
    # Move up to one or three pilot credits around the fixed periodic cadence.
    width = {"adaptive": 1, "burst": 3}.get(policy, 0)
    bias = width * max(-1, 1 - abs(prior) / reference) if reference else 0
    return used <= t * pilots / slots + bias


def _simulate(case, tape, policy, angle_rad, *, trace=None):
    theta, rho, eta = case["theta"], case["rho"], case["efficiency"]
    slots, pilots = case["slots"], case["pilots"]
    sin2, cos2 = math.sin(2 * theta), math.cos(2 * theta)
    center, contrast = math.cos(2 * angle_rad) * cos2, math.sin(2 * angle_rad) * sin2
    # Reference confidence from a linearized filter with a stationary pilot rate.
    drive = rho**2 * contrast**2 * eta * pilots / slots
    reference = math.sqrt(drive / (1 - rho**2 + drive)) if drive else 0.0
    used = 0
    prior = total = 0.0
    for t, (sign, survival, measurement) in enumerate(tape):
        is_pilot = _pilot(policy, t, used, slots, pilots, prior, reference)
        correction = math.atan2(prior * sin2, cos2) / 2
        if trace is not None:
            trace.append((is_pilot, correction))
        if is_pilot:
            used += 1
            if survival < eta and policy != "none":
                plus = math.cos(sign * theta - angle_rad) ** 2
                x = 1 if measurement < plus else -1
                # Update the posterior mean of the hidden sign from the observed bit.
                prior = (prior * (1 + x * center) + x * contrast) / (
                    1 + x * (center + prior * contrast)
                )
                prior = max(-1.0, min(1.0, prior))
        else:
            # Only the evaluator sees sign. No data outcomes enter the controller.
            total += math.sin(sign * theta - correction) ** 2
        prior *= rho
    if used != pilots or len(tape) != slots:
        raise ValueError("incomplete tape or pilot count")
    return total / (slots - pilots)


def run(seed, cases, policies, *, angle_rad=math.pi / 4):
    """Score paired mean error probabilities on the slots reserved for data."""
    policies = tuple(policies)
    if not policies or len(set(policies)) != len(policies) or not set(policies) <= set(POLICIES):
        raise ValueError("expected unique registered policy names")
    if not 0 <= angle_rad <= math.pi / 4:
        raise ValueError("analyzer angle outside the discovery grid")
    rows = []
    for case in cases:
        _validate(case)
        tape = _tape(seed, case)
        rows.append({p: _simulate(case, tape, p, angle_rad) for p in policies})
    return rows
