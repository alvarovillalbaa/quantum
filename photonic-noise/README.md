# QP-01 • Photonic noise

**Hypothesis.** A lagged polarization measurement can separate two channels with
identical single-photon statistics. The channel memory here is classical.
[Virzì et al.](https://arxiv.org/abs/2103.03698) motivate correlation-sensitive
probing. Our simulation uses different photons at different slots.

An H input rotates through `S θ` radians, where the stationary sign S is equally
likely to be +1 or −1. With probability `(1 − ρ)/2` the sign flips each slot.
The H/V mismatch probability is `sin² θ` for either sign. A ±45° analyzer
returns a ±1 bit with conditional mean `S sin(2θ)`. At positive lag k the
expected product of two bits is therefore `ρᵏ sin²(2θ)`. At θ = π/8 and ρ = 0.8
the adjacent expectation is 0.4. Independent signs give zero.

`noise.run(seed)` simulates 8,192 independent trajectory blocks per cell, two
lags and two persistence values, with ideal detection. A separate photon
checks the H/V marginal. The analytic expectation covers the stationary
telegraph model. [QP-03](../adaptive-quantum-control/README.md) also uses two
stress families. In `renewal`, the sign is redrawn independently every eight
slots with uniform random phase. Its lag correlation is `max(0, 1 − k/8)`.
In `variable`, the flip rule changes to persistence ρ/2 at the midpoint.

From this directory run `python3.12 -B -m unittest discover -s tests/unit`.
The checks cover the Born-rule path sum, boundary values, both stress
families and sampled moment agreement.

Next, contrast sign-independent loss with a detector whose efficiency varies
with the hidden sign. Such loss can bias the observed marginal.
