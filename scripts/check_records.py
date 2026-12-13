"""Optional check against the local AI experiment-kit without installation."""

from pathlib import Path
import sys

import lab

source = lab.ROOT.parent / "AI/experiment-kit/src"
if not source.is_dir():
    raise SystemExit("AI experiment-kit unavailable")
sys.path.insert(0, str(source))
from experiment_kit.input_lock import InputObservation, check_input_lock

for phase in lab.verify():
    binding = lab.read(lab.index(phase))["binding"]
    lock = binding["input_lock"]
    observations = []
    for row in lock["inputs"]:
        path = lab.ROOT / row["uri"]
        observations.append(InputObservation(**lab.observation(path)))
    check_input_lock(lab.encode(binding["record"]), lab.encode(lock), observations)
    print(phase, len(observations), "inputs checked")
for path in sorted((source / "experiment_kit").glob("*.py")):
    print(path.name, lab.digest(path.read_bytes()))
