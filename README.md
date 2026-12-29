# QUANTUM

Two connected research programs investigate satellite quantum communications and
experimental design for noisy photon channels. A third study examines how
researchers share evidence. All nine projects have executable code and local
results. The first two computational studies are complete. Physical validation,
fresh installations and the longer research program remain open.

[Interactive results brief](docs/synthesis/brief.html) · [Findings and limitations](docs/synthesis/findings.md) · [Sources](docs/literature/sources.md) · [Resume and verify](docs/architecture/workflow.md)

To switch between the two cohorts, open `docs/synthesis/brief.html` locally.
The [findings](docs/synthesis/findings.md) are readable directly on GitHub.

## Get the connected projects

Each project has its own private repository. This coordinator pins all nine
revisions and owns the shared experiments, evaluation and synthesis.

```sh
git clone --recurse-submodules https://github.com/alvarovillalbaa/quantum.git
cd quantum
```

For an existing checkout, run `git submodule update --init --recursive` once
the parent is at the desired revision. See the [split record](docs/architecture/repositories.md)
for ownership, the original combined snapshot and how to update a project.

## Research portfolio

| Repository | Question | Pinned evidence |
|---|---|---|
| [QC-01 · satellite-quantum-links](https://github.com/alvarovillalbaa/satellite-quantum-links) | How does finite sampling change useful yield under source memory limits? | [Foundation](https://github.com/alvarovillalbaa/satellite-quantum-links/blob/fa7141ae113d486c26dbb0fcfce16018e6b96d27/docs/results/optics-v1/foundation.json) |
| [QC-02 · post-quantum-authentication](https://github.com/alvarovillalbaa/post-quantum-authentication) | When does transcript authentication consume the available time? | [Foundation](https://github.com/alvarovillalbaa/post-quantum-authentication/blob/bf88cd5c3fedb542250ec9ded12cbb4279e0985e/docs/results/optics-v1/foundation.json) |
| [QC-03 · quantum-network-optimization](https://github.com/alvarovillalbaa/quantum-network-optimization) | Does planning with signature delay improve timely service? | [Replication](https://github.com/alvarovillalbaa/quantum-network-optimization/blob/344de7fb840bcb74e130941759bb2e1e40b4d418/docs/results/optics-v1/replicate.json) |
| [QC-04 · quantum-resource-estimation](https://github.com/alvarovillalbaa/quantum-resource-estimation) | When do additional source memory and bandwidth change priority? | [Search](https://github.com/alvarovillalbaa/quantum-resource-estimation/blob/acdb97866e56efabaaa77d6df0e39ef0ba3403d7/docs/results/optics-v1/search.json) |
| [QP-01 · photonic-noise](https://github.com/alvarovillalbaa/photonic-noise) | Which measurements distinguish equal marginal noise channels? | [Foundation](https://github.com/alvarovillalbaa/photonic-noise/blob/8b202b7a2698c9cf5b3373f44ab522e4678faea8/docs/results/optics-v1/foundation.json) |
| [QP-02 · quantum-experiment-discovery](https://github.com/alvarovillalbaa/quantum-experiment-discovery) | Which two-photon experiment gives the most information under loss? | [Foundation](https://github.com/alvarovillalbaa/quantum-experiment-discovery/blob/72428f20e625b68ae399c1e52aa1cc669bc93b37/docs/results/optics-v1/foundation.json) |
| [QP-03 · adaptive-quantum-control](https://github.com/alvarovillalbaa/adaptive-quantum-control) | Does adaptive calibration reduce future polarization error? | [Replication](https://github.com/alvarovillalbaa/adaptive-quantum-control/blob/1545ce5b1af2d34052d28a7803da16d13dcda5f5/docs/results/optics-v1/replicate.json) |
| [QP-04 · quantum-physical-laws](https://github.com/alvarovillalbaa/quantum-physical-laws) | Do reduced laws predict control gains on unseen regimes? | [Search](https://github.com/alvarovillalbaa/quantum-physical-laws/blob/c2df74bf6b70f8e3924862cdfebdfb50dec1cca1/docs/results/optics-v1/search.json) |
| [H-01 · autonomous-science](https://github.com/alvarovillalbaa/autonomous-science) | What does sharing experimental evidence buy at fixed evaluation cost? | [Search](https://github.com/alvarovillalbaa/autonomous-science/blob/40abbd325b768c9e08a5d9a004b46707f91edecf/docs/results/optics-v1/search.json) |

## What to reproduce

```sh
python3.12 -B scripts/check.py
python3.12 -B scripts/lab.py verify
python3.12 -B evaluation/audit.py
python3.12 -B scripts/followup.py --verify
python3.12 -B scripts/brief.py
```

These checks use the Python standard library. See the [verification record](docs/results/2026/12-13/verification.md)
for exact results and pending validation. The [registry](research-workspace.json)
maps owners. [Optics v1](docs/hypotheses/optics-v1.md) specifies the hypotheses
and [optics v2](docs/hypotheses/optics-v2.md) describes the follow-ups.
The [next research questions](docs/synthesis/findings.md#next-research-cycle)
are ordered by what the results can support.

The research runs during active sessions. The coordinator preserves original
attempts, seeds, observations and code identities. The lab has no unattended
jobs, paid services or dependency on a remote control plane.

[References](REFERENCES.md) · [Sources](SOURCES.md) · [Evidence limits](GAPS.md)
