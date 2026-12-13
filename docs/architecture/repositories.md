# Connected research repositories

The [original combined snapshot](https://github.com/alvarovillalbaa/quantum/tree/686331f493602ddc9c5379f7194ad63640816e6d)
is still in the coordinator's history. Each child began with a Git subtree
split. Its first tree matched the project directory in that snapshot exactly.
The next commit added links and local ignore rules. Scientific programs, test
inputs, datasets, result files and their recorded hashes were preserved.

## Initial version map

| Project | Extracted history | First linked revision |
|---|---|---|
| [QC-01 · satellite-quantum-links](https://github.com/alvarovillalbaa/satellite-quantum-links) | [aef5cbd4](https://github.com/alvarovillalbaa/satellite-quantum-links/commit/aef5cbd463d4232bf34bc9a03bfa2e6b71412d77) | [fa7141ae](https://github.com/alvarovillalbaa/satellite-quantum-links/commit/fa7141ae113d486c26dbb0fcfce16018e6b96d27) |
| [QC-02 · post-quantum-authentication](https://github.com/alvarovillalbaa/post-quantum-authentication) | [dc74eac0](https://github.com/alvarovillalbaa/post-quantum-authentication/commit/dc74eac0b71012f67ad26fb94d7fb850e6a69c44) | [bf88cd5c](https://github.com/alvarovillalbaa/post-quantum-authentication/commit/bf88cd5c3fedb542250ec9ded12cbb4279e0985e) |
| [QC-03 · quantum-network-optimization](https://github.com/alvarovillalbaa/quantum-network-optimization) | [db87503b](https://github.com/alvarovillalbaa/quantum-network-optimization/commit/db87503b978d45f55cdfeff009c76cf90c6a56d4) | [344de7fb](https://github.com/alvarovillalbaa/quantum-network-optimization/commit/344de7fb840bcb74e130941759bb2e1e40b4d418) |
| [QC-04 · quantum-resource-estimation](https://github.com/alvarovillalbaa/quantum-resource-estimation) | [ae850233](https://github.com/alvarovillalbaa/quantum-resource-estimation/commit/ae8502333b8a3ac757e1131cf60475c52ac6e447) | [acdb9786](https://github.com/alvarovillalbaa/quantum-resource-estimation/commit/acdb97866e56efabaaa77d6df0e39ef0ba3403d7) |
| [QP-01 · photonic-noise](https://github.com/alvarovillalbaa/photonic-noise) | [57ecda8e](https://github.com/alvarovillalbaa/photonic-noise/commit/57ecda8ef9ba5bcf5b550a634cb8f30db46cf094) | [8b202b7a](https://github.com/alvarovillalbaa/photonic-noise/commit/8b202b7a2698c9cf5b3373f44ab522e4678faea8) |
| [QP-02 · quantum-experiment-discovery](https://github.com/alvarovillalbaa/quantum-experiment-discovery) | [bbd2eb9a](https://github.com/alvarovillalbaa/quantum-experiment-discovery/commit/bbd2eb9a76c83de4134b4626c6b91a15ed404bbe) | [72428f20](https://github.com/alvarovillalbaa/quantum-experiment-discovery/commit/72428f20e625b68ae399c1e52aa1cc669bc93b37) |
| [QP-03 · adaptive-quantum-control](https://github.com/alvarovillalbaa/adaptive-quantum-control) | [c46e7df6](https://github.com/alvarovillalbaa/adaptive-quantum-control/commit/c46e7df668b23b994602257688e28da6a5634319) | [1545ce5b](https://github.com/alvarovillalbaa/adaptive-quantum-control/commit/1545ce5b1af2d34052d28a7803da16d13dcda5f5) |
| [QP-04 · quantum-physical-laws](https://github.com/alvarovillalbaa/quantum-physical-laws) | [72a835f1](https://github.com/alvarovillalbaa/quantum-physical-laws/commit/72a835f12c0fbd694828baf47a3ebee000f23b16) | [c2df74bf](https://github.com/alvarovillalbaa/quantum-physical-laws/commit/c2df74bf6b70f8e3924862cdfebdfb50dec1cca1) |
| [H-01 · autonomous-science](https://github.com/alvarovillalbaa/autonomous-science) | [e36ca3ec](https://github.com/alvarovillalbaa/autonomous-science/commit/e36ca3ec4838dfa99b557199568a89a9152b9ff4) | [40abbd32](https://github.com/alvarovillalbaa/autonomous-science/commit/40abbd325b768c9e08a5d9a004b46707f91edecf) |

[The submodule definitions](../../.gitmodules) resolve repositories relative
to the coordinator's remote, so the same layout works with HTTPS or SSH.
Git records the exact child revisions in each coordinator commit. The
[research registry](../../research-workspace.json) stays byte-identical
because the frozen experiments verify it.

## How the projects work together

- QC-01 supplies simulated contact yields. QC-02 supplies authentication
  delays. QC-03 uses both to choose contacts. QC-04 evaluates resource
  changes on matched schedules. H-01 compares search strategies on the
  QC-03 score table.
- QP-01 supplies noise trajectories. QP-02 selects an analyzer for QP-03.
  QP-04 fits models to QP-03 measurements. Only QP-03 directly imports
  a sibling Python module, from QP-01. The other exchanges run through
  the [coordinator](../../scripts/study.py).
- The coordinator also owns the independent evaluator, integrated tests,
  shared protocols and [synthesis](../synthesis/findings.md). Each project
  owns its implementation, unit tests and project-specific evidence.

## Working with pinned revisions

The complete checkout requires read access to all ten private repositories.
Use the [recursive clone instructions](../../README.md#get-the-connected-projects).
For a checkout that already has the desired parent commit, inspect
`git status --short` and `git submodule status` before updating clean
submodules with `git submodule update --init --recursive`. Preserve any
uncommitted work and local commits first. An archive of the coordinator
alone omits the child source.

A new recursive clone normally checks out the children at detached commits.
For authorized project work, create a working branch in that child before
editing. Publish the child commit first, then stage the project path in
the coordinator to advance its pin. Review `git diff --cached --submodule=log`
and run the [replay checks](workflow.md#execution) before publishing the parent.
Use a successor experiment for changes to frozen models. Keep historical
evidence links on the original revisions.
