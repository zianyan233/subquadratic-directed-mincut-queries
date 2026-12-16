#!/usr/bin/env python3
"""Check the distributed file set and recorded evidence. Does not invoke Lean."""
from hashlib import sha256
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent.parent
FILES = {
    ".gitignore", "CITATION.cff", "LICENSE", "LITERATURE.md", "README.md",
    "REVIEW.md", "STATUS.md", "lean/DirectedGlobalCut.lean", "lean/Probe.lean",
    "lean/build.log", "lean/build.sh", "lean/lake-manifest.json", "lean/lakefile.toml",
    "lean/lean-toolchain", "paper/main.pdf", "paper/main.tex", "verification/README.md",
    "verification/accept.py", "verification/verify.py", "verify.log",
}
if not __debug__:
    raise SystemExit("Run without -O so that evidence checks remain enabled.")


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def digest(name):
    path = ROOT / name
    assert path.is_file() and not path.is_symlink() and path.stat().st_size, name
    assert path.resolve().is_relative_to(ROOT), name
    return sha256(path.read_bytes()).hexdigest()


listed = {}
for line in read("SHA256SUMS").splitlines():
    h, name = line.split("  ", 1)
    assert re.fullmatch(r"[0-9a-f]{64}", h), h
    assert name in FILES and name not in listed, name
    listed[name] = h
assert set(listed) == FILES, FILES ^ set(listed)
for name, h in listed.items():
    assert digest(name) == h, name
assert (ROOT / "paper/main.pdf").read_bytes().startswith(b"%PDF-")
replay = read("verify.log")
assert replay.count("PASS ") == 5 and replay.rstrip().endswith("exit=0")
assert "4164 exhaustive" in replay and "256 dense" in replay
assert read("lean/lean-toolchain").strip() == "leanprover/lean4:v4.33.1"
manifest = json.loads(read("lean/lake-manifest.json"))
revision, = [p["rev"] for p in manifest["packages"] if p["name"] == "mathlib"]
assert revision == "0df444a360eaa60ab8c11dca51a86af692955474"
log = read("lean/build.log")
assert revision in log and log.count("exit=0") == 2
assert not re.search(r"(?im)^error:|sorryAx|declaration uses 'sorry'", log)
for name in ("DirectedGlobalCut.lean", "Probe.lean"):
    full_name = "lean/" + name
    assert "SHA256 " + name + "  " + digest(full_name) in log
    assert not re.search(r"\b(sorry|admit|axiom|unsafe|native_decide)\b", read(full_name))
probes = re.findall(r"^#print axioms (DirectedGlobalCut\.\w+)$", read("lean/Probe.lean"), re.M)
results = re.findall(r"^'(DirectedGlobalCut\.\w+)' depends on axioms: \[([^\]]+)\]$", log, re.M)
assert len(probes) == len(set(probes)) == 11
assert [name for name, _ in results] == probes
for name, values in results:
    assert set(values.split(", ")) <= {"propext", "Classical.choice", "Quot.sound"}, name
print(f"PASS: {len(FILES)} file digests; recorded finite checks and {len(probes)} axiom reports")
