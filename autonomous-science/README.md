# H-01 · Autonomous science

Does passing a finding to another search procedure improve validation
performance at a fixed number of observations? The first experiment
[replays policy searches](science.py) over a complete table of simulated
network service. These are deterministic search procedures with random
candidate order. No language-model calls are involved.

The first two thirds of development episodes split into alternating contexts.
Each procedure receives twelve candidate-context queries per trial. Isolated
researchers select local winners and alternate the designated leader. The
cooperative procedure retests a proposal from the first context in the second.
The competing procedure ranks a shared pool by worst-context performance.
The central procedure ranks six candidates by the sum of both scores.

The [search result](docs/results/optics-v1/search.json) retains all 24 selections
per procedure. They reuse one 43-episode evaluation partition, so resampling
candidate orders does not produce 24 independent replications. The partition
is held out within this ablation only. Query costs are logical counts, not
measurements of investigator time or model spending.

Run `python3.12 -B scripts/check.py` from QUANTUM. Next, randomize independent
task batches and test whether a handoff still helps when contexts disagree.
Track wall time, compute, rejections and independent replication separately.
