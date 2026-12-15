#!/usr/bin/env python3
"""Check local release files and the recorded replay / Lean acceptance evidence."""
from pathlib import Path
import hashlib
import re

root = Path(__file__).resolve().parent.parent
files = [
    "README.md", "REVIEW.md", "LITERATURE.md", "CITATION.cff", "LICENSE",
    ".gitignore", "paper/main.tex", "paper/main.pdf",
    "lean/DirectedGlobalCut.lean", "lean/Audit.lean", "lean/build-with-lock.py",
    "lean/lakefile.toml", "lean/lake-manifest.json", "lean/lean-toolchain",
    "lean/build.log", "verification/verify.py", "verification/README.md",
    "verification/accept.py", "verify.log",
]
if (root / "STATUS.md").is_file():
    files.append("STATUS.md")
for name in files:
    data = (root / name).read_bytes()
    assert data, name
    for base in (b"/" + b"Users/", b"/" + b"home/"):
        assert base not in data, name
    print(f"{hashlib.sha256(data).hexdigest()}  {name}")
assert (root / "paper/main.pdf").read_bytes().startswith(b"%PDF-")
replay = (root / "verify.log").read_text()
assert replay.count("PASS ") >= 5 and replay.rstrip().endswith("exit=0")
lean = (root / "lean/build.log").read_text()
assert lean.rstrip().endswith("exit=0")
assert "Build completed successfully" in lean
assert len(re.findall(r"depends on axioms: \[propext, Classical.choice, Quot.sound\]", lean)) == 11
assert not re.search(r"(?im)^error:|sorryAx|declaration uses 'sorry'", lean)
for name in ("lean/DirectedGlobalCut.lean", "lean/Audit.lean"):
    assert not re.search(r"\bsorry\b", (root / name).read_text())
if "STATUS.md" in files:
    assert (root / "STATUS.md").read_text().startswith("STATUS: SOLVED\n")
print("PASS release artifact and evidence checks")
