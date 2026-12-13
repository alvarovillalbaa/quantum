# Independent evaluation

The evaluator uses Python 3.12 standard-library code. It imports no project models or policies. Freeze its digest with the protocol before generating confirmation trajectories. Changes to reference calculations or thresholds after inspection require a new version and fresh confirmation episodes. The coordinator must verify raw inputs, matched episode IDs, enrollment and complete pairs before calling these functions. This directory supplies no filesystem access controls.

## Physical and scheduling references

- `physics(theta, rho, lag)` enumerates all hidden rotation histories at lags 1 through 6. The symmetric initial sign has equal probabilities. Each transition repeats the sign with probability `(1 + rho) / 2`. For two independent horizontal photons conditioned on the signs, a real Jones rotation of ±theta radians precedes diagonal and antidiagonal projections. Sum the products of the two conditional measurement means with their path weights. At π/4 each outcome reads the rotation sign directly. A nonzero value can reflect entirely classical correlated rotations.
- `oracle(rows, demands)` visits every schedule with one station per slot and at most one million possible schedules. Each capacity in the input matrix must already reflect weather, authentication completion, calibration and the deadline. Deliveries accumulate in integer bits per station, capped at that station's positive demand. The score is total useful bits divided by total requested bits. The oracle sees realized outcomes, so it provides an upper bound for a causal policy under the same fixed capacity matrix. State-dependent action costs require a different oracle.

## Two registered comparisons

Use one signed improvement per statistically independent episode. Positive means better. Keep all matched ties. Repeated slots, photon detections and variants within an episode do not qualify as independent replicates.

1. `size(diffs, delta)` uses pilot sample standard deviation `s` and a predefined positive target effect in the same units. The [normal planning approximation](https://www.itl.nist.gov/div898/handbook/prc/section2/prc222.htm) is `ceil(((z_0.9875 + z_0.80) s / delta)^2)`, floored at 64 with no cap. This targets 80% power at two-sided alpha 0.025. A constant pilot returns the floor and gives no assurance of power. Report any shortfall against the planned size separately.
2. `assess(groups)` requires exactly two named lists or tuples. For each, report the sample mean, pointwise 95% normal interval and two-sided normal tail using the paired sample standard error. These are large-sample approximations. A skewed or sparse distribution can yield unreliable coverage. Fewer than 64 episodes, fewer than 10 nonzero changes or zero sample variance yield `insufficient`, a null interval and conservative p-value 1. The minimum counts are local screening rules.
3. Apply [Holm adjustment](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/p.adjust.html) to the two p-values, retaining both claims even when one has insufficient data. A corrected p-value at most 0.05 and the sign of the improvement determine `improved` or `worsened`. The remaining eligible results are `inconclusive`. Intervals are pointwise. Verdicts alone do not establish replication, practical significance or physical validity.

## Check

From the QUANTUM root run `python3.12 -B -m unittest discover -s evaluation/tests/unit -v`. The tests use hand-constructed cases, including exact sign alternation, station saturation, a counterexample to greedy allocation and paired samples with known standard errors.
