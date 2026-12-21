"""Build the unsigned example reproducibly using Python's standard library."""
import hashlib
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent
target = root / "Labels.bsm"
with zipfile.ZipFile(target, "w") as package:
    package.writestr(zipfile.ZipInfo("module.json"), (root / "module.json").read_bytes())
print(hashlib.sha256(target.read_bytes()).hexdigest())
