#!/usr/bin/env python3
"""Validate the CVB 1.04 companion material for Computer Vision for Beginners — The Complete Course.
Checks: required files exist and are non-empty, Python artefacts compile,
the code listing runs end to end and its key outputs match the production
pack (doorway grid sum 1550, mean 62; row gradient 0/0/80/0; Sobel
horizontal 0-320-320 per row; corner centre magnitude 339.4), the
repository URL is correct, and no placeholder markers remain.
Exit 0 only when every check passes.
"""
import py_compile, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/computer-vision-beginners-course"
REQUIRED = [
    'README.md',
    'code/cvb_1_04.py',
    'code/requirements.txt',
    'exercise/exercise.md',
    'exercise/solution/solution.md',
    'validate.py',
]
PYTHON_FILES = ['code/cvb_1_04.py', 'validate.py']
PLACEHOLDERS = ["TODO", "TBD", "PLACEHOLDER", "Lorem ipsum", "XXX"]

def normalise(text):
    return " ".join(text.split())

def main():
    failures = []
    for rel in REQUIRED:
        p = ROOT / rel
        if not p.exists():
            failures.append(f"missing required file: {rel}")
        elif p.stat().st_size == 0:
            failures.append(f"required file is empty: {rel}")
    for rel in PYTHON_FILES:
        p = ROOT / rel
        if p.exists():
            try:
                py_compile.compile(str(p), doraise=True)
            except Exception as exc:
                failures.append(f"python file does not compile: {rel}: {exc}")
    # The code listing must run end to end, and its key outputs must
    # match the production pack.
    listing = ROOT / 'code/cvb_1_04.py'
    if listing.exists():
        try:
            result = subprocess.run(
                [sys.executable, str(listing)],
                capture_output=True, text=True, timeout=120,
            )
            if result.returncode != 0:
                failures.append(
                    f"code listing exited {result.returncode}: {result.stderr.strip()}"
                )
            else:
                out = normalise(result.stdout)
                expected = {
                    "doorway grid sum 1550 and mean 62": "1550.0 62.0",
                    "row gradient 0/0/80/0": "[ 0. 0. 80. 0.]",
                    "Sobel horizontal 0-320-320 per row":
                        "[[ 0. 320. 320.] [ 0. 320. 320.] [ 0. 320. 320.]]",
                    "corner centre magnitude 339.4": "339.4",
                }
                for label, needle in expected.items():
                    if needle not in out:
                        failures.append(
                            f"code listing output missing {label}: expected {needle!r}"
                        )
        except Exception as exc:
            failures.append(f"code listing could not be run: {exc}")
    readme = ROOT / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        if REPO_URL not in text:
            failures.append("README.md does not contain the correct repository URL")
    for rel in REQUIRED:
        if rel == 'validate.py':
            continue  # this file defines the marker list itself
        p = ROOT / rel
        if p.exists():
            text = p.read_text(encoding="utf-8")
            for marker in PLACEHOLDERS:
                if marker in text:
                    failures.append(f"placeholder marker found in {rel}: {marker}")
    if failures:
        for f in failures:
            print("FAIL:", f)
        return 1
    print("CVB 1.04 companion material: all checks passed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
