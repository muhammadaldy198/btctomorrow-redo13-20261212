#!/usr/bin/env python3
import os
import pathlib
import subprocess
import sys
import tempfile

repo = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(repo))
import main as entry

text = entry.TEXT.strip()
assert 1 <= len(text) <= 160, len(text)
assert "\n" not in text
with tempfile.TemporaryDirectory() as td:
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=td)
    r = subprocess.run([sys.executable, str(repo / "main.py")], env=env, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    got = (pathlib.Path(td) / "entry.txt").read_text(encoding="utf-8")
    assert got == text, (got, text)
print(f"PASS gate+clean-run chars={len(text)}")
print(text)
