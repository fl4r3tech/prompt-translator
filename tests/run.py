#!/usr/bin/env python3
"""Regression test for the linter: every translation must pass, and every raw
prompt must fail except those known to be good already (listed below)."""
import pathlib, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent
LINT = ROOT.parent / "tools" / "lint_prompt.py"
ALREADY_GOOD = {"05-already-good.txt"}
bad = []
for f in sorted((ROOT / "translations").glob("*.txt")):
    if subprocess.run([sys.executable, LINT, f], capture_output=True).returncode:
        bad.append(f"translation should pass: {f.name}")
for f in sorted((ROOT / "raw").glob("*.txt")):
    failed = subprocess.run([sys.executable, LINT, f], capture_output=True).returncode != 0
    if failed == (f.name in ALREADY_GOOD):
        bad.append(f"raw prompt {'should pass' if f.name in ALREADY_GOOD else 'should be flagged'}: {f.name}")
print("\n".join(bad) or "all lint regression cases behave as expected")
sys.exit(1 if bad else 0)
