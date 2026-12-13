"""Fetch the pinned MIT reference release into the guarded environment only."""

import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
import tempfile
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
COMMIT = "04c205a2ab537b93c000c0f9ad20374611fa7914"
URL = "https://codeload.github.com/cnqo-qcomms/SatQuMA/tar.gz/" + COMMIT
LIMIT = 16 * 1024**2


def main():
    if Path(sys.prefix) != ROOT / ".venv" or not (ROOT / ".venv/quantum-owned").is_file():
        raise SystemExit("use scripts/setup_full.py --install")
    guard = Path.home() / "Library/Application Support/LocalStorageGuard/storage_guard.py"
    subprocess.run([sys.executable, "-B", str(guard), "preflight", "--need-gib", "1"],
                   check=True)
    folder = ROOT / ".external"
    if folder.is_symlink():
        raise ValueError("linked external folder")
    folder.mkdir(exist_ok=True)
    target = folder / ("SatQuMA-" + COMMIT)
    if target.is_symlink():
        raise ValueError("linked release")
    if target.exists():
        if json.loads((target / "source.json").read_bytes())["commit"] != COMMIT:
            raise ValueError("unrecognized release")
        return
    with urllib.request.urlopen(URL, timeout=30) as response:
        data = response.read(LIMIT+1)
    if len(data) > LIMIT:
        raise ValueError("reference too large")
    with tempfile.TemporaryDirectory(dir=folder) as temp:
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
            members = archive.getmembers()
            if len(members) > 500 or sum(m.size for m in members) > 4 * LIMIT:
                raise ValueError("unexpected release size")
            if any(not (m.isfile() or m.isdir()) for m in members):
                raise ValueError("unexpected link or device")
            archive.extractall(temp, filter="data")
        tree = Path(temp) / target.name
        for f in ("LICENSE", "inputfiles/input.txt", "SatQuMA_2.0.0-beta.py"):
            if not (tree / f).is_file():
                raise ValueError("incomplete v2 release")
        receipt = {"url": URL, "commit": COMMIT, "sha256": hashlib.sha256(data).hexdigest()}
        with (tree / "source.json").open("x") as f:
            json.dump(receipt, f)
        tree.rename(target)


if __name__ == "__main__":
    main()
