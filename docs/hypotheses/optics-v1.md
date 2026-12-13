# Optics v1 · analysis protocol

Registered before the first full pilot. Model construction included unit tests,
calibration of the bit scale, archive inspection and a 24-episode integration
smoke test with seed 77. All of these are development work.

1. Estimate whether an adaptive pilot schedule reduces mean residual error
   versus the best development fixed cadence. Each paired episode averages
   twelve 64-slot trajectories with exactly sixteen pilot opportunities each.
   The controller sees only pilot observations. Emission slots, latent channel,
   loss and observation random numbers are shared across policies. Score
   conditional error probabilities on each policy's subsequent data slots.
   Positive improvement means fixed minus adaptive.
2. Estimate whether including serialization in a forecast planner improves the
   fraction of station demand met before deadlines. Use the same selected
   horizon, weather weighting and actual authentication in both arms. Positive
   improvement means aware minus blind. Both planners see expected pass yield,
   deadline slack and clear probability. Neither sees the future weather draws.
   A separate exhaustive planner uses realized outcomes as an upper bound.

## Design

The 8 GB published decoy-state results are indivisible actions. Sample four
sequential opportunities, three stations and one choice per opportunity.
Drawing elevation indices with replacement creates synthetic schedules.
Each station has independent fixed demand within an episode. Sample one of
three equally probable residual slack regimes for the episode. Deferred gives
2 seconds at 100 kb/s, fast and tight use 20–900 ms uniform slack at 1 Mb/s
and 100 kb/s respectively. These are imposed stress conditions after ordinary
processing. Require two serialized signatures with pre-provisioned public keys.
Use one common uniform cloud draw across stations per opportunity on the
renewal challenge and independent draws otherwise. Each clear probability
is uniform on [0.25, 0.95]. Deadline equality counts as on time.

The first 96 episodes estimate variability and identify failure modes.
Evaluate all predeclared candidates again on 128 new development episodes.
Select the lowest mean error in each class and the highest mean service among
12 forecast planners on this second sample. Break ties in declaration order.
Freeze choices, source digests, data and evaluation rules before issuing fresh
random seeds. Use the larger paired sample size from search with Bonferroni
planning at 80% power, target 0.003 absolute error and 0.05 absolute service.
Cap at 512, flag any shortfall. No extra sampling after examining the scores.

Confirmation uses hidden-sign renewal blocks with random phase and elevation
indices 1 mod 4. Replication uses a mid-contact drop in persistence and
indices 3 mod 4. Development uses stationary telegraph noise and even indices.
Within each cohort apply Holm at 5% to both predeclared paired contrasts with
pointwise 95% normal intervals. Require improvement in both cohorts for
a repeatable advantage in these simulations. Report both estimates and target
sizes even for negative or underpowered findings. The two challenge cohorts
test transfer. They do not represent two independent implementations.

## Exploratory only

Physical relationship fitting, alternative resource costs, policy search
ablations, local CPU timings and pilot-debited yield sensitivity are descriptive.
Preserve the 16 disagreements in zero-yield classification from development.
The ideal-photon proxy must never replace a missing decoy-state reference.
Never infer hardware performance, deployed network utility or cryptographic
security. A successor must re-register, use new cases and preserve this record.
