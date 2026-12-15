#!/usr/bin/env python3
import fcntl
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
commands = [["lean", "--version"], ["lake", "build"], ["lake", "env", "lean", "Audit.lean"]]
with open("/tmp/math-sprint-lean-build.lock", "a") as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    for cmd in commands:
        print("$ " + " ".join(cmd), flush=True)
        r = subprocess.run(cmd, cwd=here)
        print("exit=" + str(r.returncode), flush=True)
        if r.returncode:
            sys.exit(r.returncode)
