# Sources and scope

| Source | Use | Boundary |
|---|---|---|
| [Sidhu et al., finite-key performance](https://arxiv.org/abs/2301.13209) | Random-bit storage, finite measurement blocks and constrained satellite passes | A simulation study |
| [Jasminder S. Sidhu, SatQKD_sim_data v1.1.0](https://zenodo.org/records/8101679) | 120 rows projected from the three Fig. 5a left-axis CSVs under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Four columns retained, numeric types normalized, all other columns omitted |
| [SatQuMA v2.0.0](https://github.com/cnqo-qcomms/SatQuMA/commit/04c205a2ab537b93c000c0f9ad20374611fa7914) | Reference decoy-state simulator and input format | Source inspected. Numerical execution pending |
| [FIPS 204, Table 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf#page=26) | ML-DSA-65 emits 3,309-byte signatures | Transcript, directions and bandwidth are our scenarios |
| [Experimental QKD authentication](https://arxiv.org/abs/2009.04662) | Motivation for studying authenticated classical traffic | Different protocols and implementation |
| [Photon polarization noise correlations](https://arxiv.org/abs/2103.03698) and [correlated-channel experiments](https://arxiv.org/abs/quant-ph/0403024) | Motivation for temporal witnesses and joint readouts | Our two-state rotations are classical stochastic noise on qubits |
| [Opportunistic scheduling](https://arxiv.org/abs/2512.12514) | Prior work on single-downlink resource allocation | Our objective is direct per-station demand and deadline service |

## Data provenance

The archive had 462,957 bytes. Its MD5 matched the published
`840ea08bf010513ead020cfc4adb8331`. Its observed SHA-256 was
`6f287876626049693e106bd707d3847a37284a6e9125b9ea2f5dd85705b222bd`.
The [extractor](https://github.com/alvarovillalbaa/satellite-quantum-links/blob/fa7141ae113d486c26dbb0fcfce16018e6b96d27/reference.py) selected all 40 rows
per memory setting. The [data](https://github.com/alvarovillalbaa/satellite-quantum-links/blob/fa7141ae113d486c26dbb0fcfce16018e6b96d27/fig5a.json)
carry the attribution and source digest. No archive or satellite telemetry
is stored. All visibility schedules, weather, residual slack, pilot efficiencies
and demands were generated locally. A novelty review remains open.
