# Two experiments in quantum communication and photon measurement

13 December 2026 · [Interactive brief](brief.html) · [Evidence sources](../literature/sources.md)

**Account for authentication when deadlines are tight. Keep periodic calibration
as the baseline.** The simulated scheduler improved on a matched planner that
ignored signature time. Its advantage over a simple greedy scheduler did not
repeat. The adaptive timing policy did not establish an improvement.

## Two predeclared tests

The [96-episode pilot](../results/optics-v1/pilot.json) and
[128-episode search](../results/optics-v1/search.json) selected different
winners. The [freeze](../../evaluation/docs/results/optics-v1/freeze.json)
used the second sample as specified. The two challenge samples had 64 new
episodes each, enough for the planning rule without hitting the cap.
Each episode contributed one paired difference per question.

| Mean benefit in percentage points | Confirmation with renewal noise | Replication with changing persistence |
|---|---:|---:|
| Demand served by deadline | +1.545 [0.331, 2.758] | +1.455 [0.497, 2.413] |
| Holm-adjusted p | 0.0252 | 0.0058 |
| Reduction in polarization error | +0.010 [−0.088, 0.109] | −0.023 [−0.101, 0.054] |
| Holm-adjusted p | 0.838 | 0.552 |

Intervals are pointwise 95% normal approximations. The [confirmation](../../evaluation/docs/results/optics-v1/confirm.json)
and [replication](../../evaluation/docs/results/optics-v1/replicate.json)
use disjoint geometry indices, new seeds and different weather assumptions.
Each comparison uses the same implementation across cohorts. Independent
checks cover the physical identity, scheduling bounds and statistical readout.

### Why timing helped

There were 25 service improvements in 128 paired schedules. The rest tied.
Twenty-three improvements occurred in the tight regime, two on faster links
and none with deferred processing. Sparse effects warrant caution with the
normal approximation. Both means fell below the five-point planning effect.

The signature-aware planner delivered **34.59%** and **35.02%** of fixed
demand, against 33.05% and 33.56% for the matched delay-blind planner.
Greedy service was 34.97% and 34.97%. The exact hindsight bounds were
37.38% and 39.27%. See the [first](https://github.com/alvarovillalbaa/quantum-network-optimization/blob/344de7fb840bcb74e130941759bb2e1e40b4d418/docs/results/optics-v1/confirm.json)
and [second](https://github.com/alvarovillalbaa/quantum-network-optimization/blob/344de7fb840bcb74e130941759bb2e1e40b4d418/docs/results/optics-v1/replicate.json)
episode tables. Timing regimes are imposed stress tests. Their frequencies
do not estimate operational traffic.

The [local OpenSSL run](https://github.com/alvarovillalbaa/post-quantum-authentication/blob/bf88cd5c3fedb542250ec9ded12cbb4279e0985e/docs/results/optics-v1/foundation.json)
verified nine ML-DSA-65 signatures, each 3,309 bytes, and rejected an altered
message. A pair takes 529.44 ms to serialize at 100 kb/s and 52.944 ms at
1 Mb/s. Median local wall times were 7.35 ms to sign and 6.13 ms to verify,
including process startup. Only serialization enters the primary comparison.

### Where modeling could have misled us

The [idealized optical model](https://github.com/alvarovillalbaa/satellite-quantum-links/blob/fa7141ae113d486c26dbb0fcfce16018e6b96d27/docs/results/optics-v1/foundation.json)
reversed 33 of 5,151 simulated rankings after a finite-sample penalty. It
also predicted positive yield in all 16 cases where the published simulation
returned zero. The mean absolute discrepancy across 120 rows was 271,192
bits. Differences in photon statistics, geometry and optimization prevent
attributing this discrepancy to any single factor. We used the original
decoy-state simulation entries for scheduling. The physics-to-link transfer
through residual error remains a separate sensitivity calculation.

The [resource comparison](https://github.com/alvarovillalbaa/quantum-resource-estimation/blob/acdb97866e56efabaaa77d6df0e39ef0ba3403d7/docs/results/optics-v1/search.json)
gave a 23.78-point gain for doubling memory and 6.30 points for tenfold
bandwidth under the fixed search scenarios. With memory costing four times
as much, the choice changed to bandwidth. The aggregate choice under that
cost ratio was different in the pilot. Whole pass durations were assumed
feasible. No real procurement prices or flight data were used.

### What the physics projects found

The [noise study](https://github.com/alvarovillalbaa/photonic-noise/blob/8b202b7a2698c9cf5b3373f44ab522e4678faea8/docs/results/optics-v1/foundation.json)
gave nearly identical horizontal/vertical error rates around 6.6% for two
channels. Adjacent diagonal outcomes had a mean product of −0.014 for
independent signs and +0.200 under persistence. A [72-case independent calculation](../../evaluation/docs/results/optics-v1/foundation.json)
matched the analytical expectation to within 1.2 × 10⁻¹⁶.
These are classical temporal correlations in rotations of qubits.

The [measurement search](https://github.com/alvarovillalbaa/quantum-experiment-discovery/blob/72428f20e625b68ae399c1e52aa1cc669bc93b37/docs/results/optics-v1/foundation.json)
selected a 45° analyzer and the shortest lag among 36 designs. Its analyzer
fed the calibration study. The burst rule won development by a small margin
but did not repeat that gain in the two [challenge](https://github.com/alvarovillalbaa/adaptive-quantum-control/blob/1545ce5b1af2d34052d28a7803da16d13dcda5f5/docs/results/optics-v1/confirm.json)
[cohorts](https://github.com/alvarovillalbaa/adaptive-quantum-control/blob/1545ce5b1af2d34052d28a7803da16d13dcda5f5/docs/results/optics-v1/replicate.json).
Selection among three [predictive formulas](https://github.com/alvarovillalbaa/quantum-physical-laws/blob/c2df74bf6b70f8e3924862cdfebdfb50dec1cca1/docs/results/optics-v1/search.json)
reduced held-regime RMSE for the burst gain from 0.0198 to 0.0164 in development.
The largest errors occurred at high persistence. No universal law is established.

### Sharing findings

In [24 offline search trials](https://github.com/alvarovillalbaa/autonomous-science/blob/40abbd325b768c9e08a5d9a004b46707f91edecf/docs/results/optics-v1/search.json)
the cooperative procedure scored 33.11% service versus 31.91% for the isolated
procedure, 33.04% for competing proposals and 32.01% for centralized selection.
Every procedure received twelve logical queries. The trials shared validation
episodes. They cannot establish that collaborating language models produce
better science. That question requires independently randomized research tasks.

## What changed in the second study

1. **Explicit weather branches.** A new finite-horizon planner considered
   successful and failed contacts separately. With accurate forecasts it
   improved expected service over greedy by 0.214, 0.216 and 0.162 points
   in [telegraph](https://github.com/alvarovillalbaa/quantum-network-optimization/blob/344de7fb840bcb74e130941759bb2e1e40b4d418/docs/results/optics-v2/telegraph.json),
   [renewal](https://github.com/alvarovillalbaa/quantum-network-optimization/blob/344de7fb840bcb74e130941759bb2e1e40b4d418/docs/results/optics-v2/renewal.json)
   and [variable](https://github.com/alvarovillalbaa/quantum-network-optimization/blob/344de7fb840bcb74e130941759bb2e1e40b4d418/docs/results/optics-v2/variable.json)
   batches of 256 episodes each. With probabilities deliberately inverted,
   the differences were +0.039, −0.076 and −0.024 points. Accurate-model
   dominance follows from the optimization. Its small magnitude and
   sensitivity to forecast errors are the relevant results.
2. **Exact pair discrimination.** Across [72 cases](https://github.com/alvarovillalbaa/quantum-experiment-discovery/blob/72428f20e625b68ae399c1e52aa1cc669bc93b37/docs/results/optics-v2/crossover.json)
   the new solver integrated over lost pairs and binomial readout counts.
   At θ = 0.26 rad, ρ = 0.86 and photon efficiency 0.75 the one-pair error
   tied at 47.01%. For 128 independent pairs, error was 18.18% for local
   product measurements and 2.56% for ideal singlet projection. The latter
   matched the former at 22.05% relative coincidence efficiency. This compares
   two complete readouts and assumes known channel parameters. It cannot
   establish an advantage attributable solely to entanglement.

## Next research cycle

1. Estimate the smallest forecast miscalibration that erases the exact
   planner's benefit. Test calibrated and stale predictions on independent
   weather histories. Keep greedy and the frozen planner as controls.
2. Challenge the 22% threshold with uncertain rotation angles, detector
   background and non-independent pairs. Include the joint product-state
   readout to separate preparation from detector effects.
3. After the storage preflight passes, run the isolated numerical checks and
   reproduce a decoy-state reference before transferring variable calibration
   errors into a new scheduling study. Model contention from longer passes.
4. Repeat the research-method comparison over independent task batches.
   Preserve failed proposals, evaluation cost and actual research time.
   Keep the original cohorts excluded from future confirmation.
