# Operating the quantum laboratory

This repository coordinates nine pinned submodules. Each project owns its model, tests,
limits and results. The separate evaluation directory owns the reference checks
and statistics. Start with README.md, research-workspace.json and the active protocol.

Check the coordinator and affected child repositories for work before editing.
Follow docs/architecture/repositories.md for ownership and pin updates. Keep
child changes in their owning repository and preserve the frozen input paths.

- Run only in active sessions. No background scheduling, remote publication or paid services.
- Use Python 3.12 with -B for the small experiment. Before any installation or
  large operation check the user's storage policy and run Storage Guard. No LAB exception applies.
- Before a new result inspect status and verify completed phases. Keep original
  protocols and outcomes including failed attempts. Make successor versions for changes.
- Give independent reviewers frozen inputs, public assumptions and raw observations.
  Only the evaluator selects confirmation seeds after candidate freeze. Never train
  or tune on confirmation or replication measurements.
- Preserve the source snapshot needed for replay. Exchange versioned measurements
  with hashes, explicit units and scope. No sibling workspace changes.
- Simulated yields cannot establish security or flight performance. A local
  cryptographic check covers only the measured implementation and inputs.
- Keep results compact. Update the linked synthesis, including nulls, constraints
  and next questions. Do not initialize Git or publish without authorization.
