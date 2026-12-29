# Verification on 13 December 2026

[Reproduction commands](../../../architecture/workflow.md) · [Study outcomes](../../../synthesis/findings.md)

| Check | Outcome |
|---|---|
| Python 3.12.14 focused suite | 56 tests passed, including incomplete batches, changed inputs, optical identities, release deadlines and scheduling counterexamples |
| V1 exact replay | All six phases passed. Reused the archived nine local OpenSSL timing pairs and verified their medians |
| V2 exact replay | All four batches passed, including 768 schedule episodes and 72 optical conditions |
| Independent challenge audit | Matched every one of 128 optimal scores. All 384 recorded planner scores were attainable |
| Input locks | AI experiment-kit checked 17, 23, 30, 37, 39 and 43 input observations respectively |
| Research brief | Regenerated HTML matched the saved file. Local links checked statically. Browser layout unverified |
| Git whitespace | Root has no Git history. Checked individual files using git diff --no-index --check against /dev/null |
| Storage Guard | 0.2 GiB free, 38.0 GiB needed with reserve. No installations, external simulator execution or environment creation |

The [independent audit](../../../../evaluation/audit.py) reconstructed the opportunity
matrices from saved seeds and propagated sets of attainable residual demands.
There were 338 clear, positive and timely opportunities and 88 missed in
confirmation. Replication had 297 and 93 respectively. This checks availability,
not which route was taken. The control means were recomputed from per-episode
errors. The audit does not independently reconstruct every photon trajectory.

The following SHA-256 values bind this report to the checked files. The
matrix digest covers the concatenated cohort list serialized as compact JSON.

| Object | SHA-256 |
|---|---|
| [V1 last receipt](../../optics-v1/replicate.json) | `25cc0d36a9921401a1e2d8b02dd0c67c07e52bfdec592dc81ca2341ef33082d2` |
| [V2 manifest](../../optics-v2/summary.json) | `fad55c0c26c271128dd38a16d6240a709f63e986d99986be0f258710fbe4ca99` |
| Independent opportunity matrices | `80d171319ca61652c842217cfb8e194a45642c1f404208964b7f0892455b5c8a` |
| AI experiment-kit input_lock.py | `4929ed590bcfb18c8ef25f1eb2429a969474e7b95e46a8cbdec35d8d9bb755c6` |
| AI experiment-kit records.py | `6b7134ee10f135981aee80c59d57eede7ecc48bd91d174044da7c852521be944` |

No paid services, hardware access, unattended processes or Git publication.
These are local software and model checks. All physical claims remain open.
