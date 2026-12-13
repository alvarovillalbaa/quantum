# Operating an active research session

The [quantum repository](https://github.com/alvarovillalbaa/quantum) pins
nine [independent project repositories](repositories.md) as Git submodules.
Initialize them using the [checkout instructions](../../README.md#get-the-connected-projects).
Run commands at the coordinator root. Receipt paths are relative to that directory.

## Execution

Run the following from the workspace root with Python 3.12. Existing data
can be replayed offline. New foundation measurements require an OpenSSL
with ML-DSA-65 and a POSIX host with /dev/stdin.

```sh
python3.12 -B scripts/check.py
python3.12 -B scripts/lab.py status
python3.12 -B scripts/lab.py verify
python3.12 -B evaluation/audit.py
python3.12 -B scripts/followup.py --verify
python3.12 -B scripts/check_records.py
```

The last check is optional and reads the neighboring AI experiment-kit.
It independently checks each v1 record and input lock against observed bytes.
It does not modify that checkout or install a package.

`scripts/lab.py step` runs one missing batch. `resume --through freeze`
advances the development stages. After the candidate freeze an independent
evaluator uses `resume --through replicate` to generate fresh challenge
seeds. `scripts/followup.py` executes missing second-study batches. Completed
batches are retained. Nothing wakes up between sessions. Verification
recomputes simulations from saved seeds and validates the original local
timings without pretending to reproduce the same wall times.

## Evidence and recovery

- Foundation tasks run with two workers. The study integrates the selected
  analyzer, external pass table, forecasts and authentication costs.
  Schedules feed the resource and search studies. A separate evaluator
  owns exact references and statistical assessment.
- Each v1 request binds source, protocol, data, previous receipts and outcomes
  by SHA-256 and size. Project results live under each owner's docs/results.
  The root keeps the request, aggregate and completion receipt. Counts,
  actual wall time for completed batches, Python version and zero paid cost
  are recorded. An unfinished request reserves the same seed on retry.
- A per-script foreground lock serializes v1. The coordinator links each
  finished artifact atomically and refuses different content on retry.
  Failures retain a short diagnostic. Investigate partial measurements
  before resuming. Never delete or rewrite a completed batch to improve a result.
- V2 binds separate sources to the v1 replication receipt. It checkpoints
  each deterministic batch. Run its verification before using any output.
  Local file hashes detect drift. File access is shared, so the separation
  between researchers and evaluators is procedural.
- For a new cycle read the synthesis, specify one change and a competing
  explanation, register the new design, then add a separate successor module
  and results directory following the v2 example. Keep v1 model files and
  registry unchanged so old replays remain possible. Give the evaluator
  newly generated data after code selection. Do not reuse the two v1
  challenge cohorts as future confirmation.

## Full scientific environment

`python3.12 -B scripts/setup_full.py` checks the 8 GiB allowance plus 30 GiB
reserve. During a future active session, once the check passes,
`python3.12 -B scripts/setup_full.py --install` uses Storage Guard's
serialized setup. It creates a project-owned environment, resolves direct
pins to a hashed requirements.lock, installs only there, fetches the pinned
SatQuMA release into .external and runs the focused suite plus
[optional numerical checks](../../scripts/full_reference.py).

The optional checks compare QuTiP two-qubit observables and run a constant
channel through SatQuMA. Reproducing the optimized Fig. 5a passes requires
matching the original geometry, protocol inputs, optimizer and loss profiles
separately. Do not infer publication-level reproduction from the smoke check.
No cleanup of unrelated data or shared environments is authorized.
