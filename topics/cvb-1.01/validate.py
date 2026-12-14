#!/usr/bin/env python3
"""Validate the CVB 1.01 companion material for Computer Vision for Beginners — The Complete Course.
Checks: required files exist and are non-empty, Python files compile,
the code listing runs end to end and its key outputs match the
production pack (lamp grid sum 2000, mean 80, uint8 wrap 240 + 30 -> 14),
the repository URL is present in the README, and no placeholder
markers remain.
Exit 0 only when every check passes.
"""
import py_compile, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/computer-vision-beginners-course"
REQUIRED = [
    'README.md',
    'code/cvb_1_01.py',
    'code/requirements.txt',
    'exercise/exercise.md',
    'exercise/solution/solution.md',
    'validate.py',
]
PYTHON_FILES = ['code/cvb_1_01.py', 'validate.py']
TEXT_FILES = [
    'README.md',
    'code/cvb_1_01.py',
    'code/requirements.txt',
    'exercise/exercise.md',
    'exercise/solution/solution.md',
]
PLACEHOLDERS = ["TODO", "TBD", "PLACEHOLDER", "Lorem ipsum", "XXX"]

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
    readme = ROOT / "README.md"
    if readme.exists():
        text = readme.read_text(encoding="utf-8")
        if REPO_URL not in text:
            failures.append("README.md does not contain the correct repository URL")
    for rel in TEXT_FILES:
        p = ROOT / rel
        if p.exists():
            text = p.read_text(encoding="utf-8")
            for marker in PLACEHOLDERS:
                if marker in text:
                    failures.append(f"placeholder marker found in {rel}: {marker}")
    # Run the code listing end to end and check its key outputs.
    listing = ROOT / 'code/cvb_1_01.py'
    if listing.exists():
        with tempfile.TemporaryDirectory() as tmp:
            try:
                result = subprocess.run(
                    [sys.executable, str(listing)],
                    cwd=tmp, capture_output=True, text=True, timeout=60,
                )
            except Exception as exc:
                failures.append(f"code listing could not be run: {exc}")
                result = None
        if result is not None:
            if result.returncode != 0:
                failures.append(
                    f"code listing exited {result.returncode}: {result.stderr.strip()}"
                )
            else:
                out = result.stdout
                if "(5, 5)" not in out:
                    failures.append("code listing output missing shape (5, 5)")
                if "20 240" not in out:
                    failures.append("code listing output missing min/max 20 240")
                if "80.0" not in out:
                    failures.append("code listing output missing mean 80.0")
                if "True" not in out:
                    failures.append("code listing output missing save/reload check True")
                # The uint8 wrap line prints the single value 14 on its own line.
                if "\n14\n" not in f"\n{out}":
                    failures.append("code listing output missing uint8 wrap value 14")
        # Verify the lamp grid itself: sum 2000 and mean 80.
        try:
            namespace = {}
            with tempfile.TemporaryDirectory() as tmp:
                import os
                previous = os.getcwd()
                os.chdir(tmp)
                try:
                    exec(compile(listing.read_text(encoding="utf-8"),
                                 str(listing), "exec"), namespace)
                finally:
                    os.chdir(previous)
            lamp = namespace.get("lamp")
            if lamp is None:
                failures.append("code listing does not define the lamp grid")
            else:
                if int(lamp.sum()) != 2000:
                    failures.append(f"lamp grid sum is {int(lamp.sum())}, expected 2000")
                if float(lamp.mean()) != 80.0:
                    failures.append(f"lamp grid mean is {float(lamp.mean())}, expected 80.0")
        except Exception as exc:
            failures.append(f"could not verify lamp grid values: {exc}")
    if failures:
        for f in failures:
            print("FAIL:", f)
        return 1
    print("CVB 1.01 companion material: all checks passed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
