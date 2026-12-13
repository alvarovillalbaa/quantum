# QUANTUM

Two connected research programs investigate satellite quantum communications and
experimental design for noisy photon channels. A third study examines how
researchers share evidence. All nine projects have executable code and local
results. The first two computational studies are complete. Physical validation,
fresh installations and the longer research program remain open.

[Interactive results brief](docs/synthesis/brief.html) · [Findings and limitations](docs/synthesis/findings.md) · [Sources](docs/literature/sources.md) · [Resume and verify](docs/architecture/workflow.md)

To switch between the two cohorts, open `docs/synthesis/brief.html` locally.
The [findings](docs/synthesis/findings.md) are readable directly on GitHub.

## Research portfolio

| Project | Question | Evidence |
|---|---|---|
| [QC-01](./satellite-quantum-links/README.md) | How does finite sampling change useful yield under source memory limits? | [Foundation](satellite-quantum-links/docs/results/optics-v1/foundation.json) |
| [QC-02](./post-quantum-authentication/README.md) | When does transcript authentication consume the available time? | [Foundation](post-quantum-authentication/docs/results/optics-v1/foundation.json) |
| [QC-03](./quantum-network-optimization/README.md) | Does planning with signature delay improve timely service? | [Replication](quantum-network-optimization/docs/results/optics-v1/replicate.json) |
| [QC-04](./quantum-resource-estimation/README.md) | When do additional source memory and bandwidth change priority? | [Search](quantum-resource-estimation/docs/results/optics-v1/search.json) |
| [QP-01](./photonic-noise/README.md) | Which measurements distinguish equal marginal noise channels? | [Foundation](photonic-noise/docs/results/optics-v1/foundation.json) |
| [QP-02](./quantum-experiment-discovery/README.md) | Which two-photon experiment gives the most information under loss? | [Foundation](quantum-experiment-discovery/docs/results/optics-v1/foundation.json) |
| [QP-03](./adaptive-quantum-control/README.md) | Does adaptive calibration reduce future polarization error? | [Replication](adaptive-quantum-control/docs/results/optics-v1/replicate.json) |
| [QP-04](./quantum-physical-laws/README.md) | Do reduced laws predict control gains on unseen regimes? | [Search](quantum-physical-laws/docs/results/optics-v1/search.json) |
| [H-01](./autonomous-science/README.md) | What does sharing experimental evidence buy at fixed evaluation cost? | [Search](autonomous-science/docs/results/optics-v1/search.json) |

## What to reproduce

```sh
python3.12 -B scripts/check.py
python3.12 -B scripts/lab.py verify
python3.12 -B evaluation/audit.py
python3.12 -B scripts/followup.py --verify
python3.12 -B scripts/brief.py
```

These checks use the Python standard library. See the [verification record](docs/results/verification-2026-12-13.md)
for exact results and pending validation. The [registry](research-workspace.json)
maps owners. [Optics v1](docs/hypotheses/optics-v1.md) specifies the hypotheses
and [optics v2](docs/hypotheses/optics-v2.md) describes the follow-ups.
The [next research questions](docs/synthesis/findings.md#next-research-cycle)
are ordered by what the results can support.

The research runs during active sessions. The coordinator preserves original
attempts, seeds, observations and code identities. The lab has no unattended
jobs, paid services or dependency on a remote control plane.
