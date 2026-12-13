"""Classical two-state rotation noise on an H-polarized photon stream."""

import math
import random
from statistics import fmean


def correlation(theta, rho, lag):
    """Conditional diagonal-product expectation at a positive lag."""
    if not math.isfinite(theta) or not -1 <= rho <= 1:
        raise ValueError("invalid angle or persistence")
    if type(lag) is not int or lag < 1:
        raise ValueError("lag must be a positive integer")
    return math.sin(2 * theta) ** 2 * rho**lag


def trajectory(rng, rho, slots, family="telegraph"):
    """Stationary Markov signs by default, with two model-mismatch challenges."""
    if not -1 <= rho <= 1 or type(slots) is not int or slots < 1:
        raise ValueError("invalid Markov trajectory")
    if family not in ("telegraph", "renewal", "variable"):
        raise ValueError("unknown rotation family")
    sign = rng.choice((-1, 1))
    phase = rng.randrange(8) if family == "renewal" else 0
    for step in range(slots):
        if family == "renewal":
            if step and (step + phase) % 8 == 0:
                sign = rng.choice((-1, 1))
        else:
            persistence = rho / 2 if family == "variable" and step >= slots // 2 else rho
            if step and rng.random() < (1 - persistence) / 2:
                sign = -sign
        yield sign


def run(seed):
    """Independent trajectory blocks for a fixed-angle diagnostic."""
    theta, blocks = 0.26, 8192
    rng = random.Random(seed)
    rows = []
    for rho in (0.0, 0.86):
        for lag in (1, 4):
            errors = products = 0
            for _ in range(blocks):
                signs = tuple(trajectory(rng, rho, lag + 1))
                # Independent H/V reference photon in a separate channel copy.
                errors += rng.random() < math.sin(signs[0] * theta) ** 2
                pair = 1
                for sign in (signs[0], signs[-1]):
                    plus = math.cos(sign * theta - math.pi / 4) ** 2
                    pair *= 1 if rng.random() < plus else -1
                products += pair
            rows.append({
                "rho": rho, "lag_slots": lag,
                "hv_error": errors / blocks,
                "diagonal_product": products / blocks,
                "expected_product": correlation(theta, rho, lag),
            })
    return {
        "theta_rad": theta, "blocks_per_cell": blocks,
        "expected_hv_error": math.sin(theta) ** 2, "cells": rows,
        "mean_abs_product_error": fmean(
            abs(r["expected_product"] - r["diagonal_product"]) for r in rows
        ),
    }
