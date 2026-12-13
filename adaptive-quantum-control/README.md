# QP-03 • Adaptive quantum control

**Hypothesis.** Concentrating calibration attempts when the sign estimate is
uncertain lowers the residual polarization error of subsequent data photons.
[Satellite polarization tracking](https://www.nature.com/articles/s41598-026-55812-2)
motivates the application. This is a synthetic two-state receiver.

`control.run(seed, cases, policies, angle_rad=...)` returns one row per case.
Each case supplies an ID, θ in radians, nominal sign persistence ρ, pilot
detection efficiency, slots, pilot count and optional noise family.
[QP-01](../photonic-noise/README.md) generates the hidden signs. Every policy
receives the same slot-indexed loss and measurement draws. Each slot carries
one attempted photon. A lost pilot consumes its slot.

The receiver assumes known θ and nominal ρ even when the noise family
changes. A detected H pilot is analyzed at the [QP-02](../quantum-experiment-discovery/README.md)
angle. Bayes' rule updates the estimated mean sign m, then the next-slot
prediction multiplies it by ρ. Before observing any data photon the controller
uses the correction `atan2(m sin(2θ), cos(2θ))/2` radians. This minimizes
conditional expected squared sine error for the assumed binary distribution.

| Policy | Pilot timing |
|---|---|
| none | Periodic slots reserved, observations ignored |
| periodic | Uniformly spaced attempts |
| front | All attempts at the beginning |
| adaptive | Advance or defer up to one pilot credit relative to periodic timing |
| burst | Allow three credits of timing flexibility |

At slot t, an adaptive policy compares consumed pilots to `t × pilots/slots`
plus a bias scaled by `1 − abs(m)/reference`, clipped to ±1 before applying
the credit limit. The reference is `sqrt(d/(1 − ρ² + d))`, with d equal to ρ²
times squared measurement contrast, efficiency and the pilot fraction.
Zero drive restores periodic timing. A final capacity check ensures the
exact budget even if the remaining slots all have to be pilots.

The score averages `sin²(S θ − correction)` over all data slots. Policies
can select different data timestamps. The score is a conditional error
probability, excluding the separate transmission-loss model. Equal pilot
counts let the link model charge the same time fraction for each.

From this directory run
`PYTHONPATH=../photonic-noise python3.12 -B -m unittest discover -s tests/unit`.
The checks include a future-tape substitution, no-information limits, exact
budgets, policy reordering and a hand-computed update.
Next, vary actuation delay while preserving the number of detection attempts.
