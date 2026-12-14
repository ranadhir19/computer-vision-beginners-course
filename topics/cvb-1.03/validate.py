#!/usr/bin/env python3
"""Validate the CVB 1.03 companion material for Computer Vision for Beginners — The Complete Course.
Checks: required files exist and are non-empty, Python artefacts compile,
the code listing runs end to end (subprocess) and its key outputs match
the production pack (beacon grid sum 650, mean 26; blur patch outputs
32.2 / 41.1 / 54.4; sharpen centre 250; SciPy agreement True),
the repository URL is correct, and no placeholder markers remain.
Exit 0 only when every check passes.
"""
import py_compile, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/computer-vision-beginners-course"
REQUIRED = [
    "README.md",
    "code/cvb_1_03.py",
    "code/requirements.txt",
    "exercise/exercise.md",
    "exercise/solution/solution.md",
    "validate.py",
]
PYTHON_FILES = ["code/cvb_1_03.py", "validate.py"]
MARKDOWN_FILES = [
    "README.md",
    "exercise/exercise.md",
    "exercise/solution/solution.md",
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
    for rel in MARKDOWN_FILES:
        p = ROOT / rel
        if p.exists():
            text = p.read_text(encoding="utf-8")
            for marker in PLACEHOLDERS:
                if marker in text:
                    failures.append(f"placeholder marker found in {rel}: {marker}")
    # Run the code listing end to end and check its key outputs.
    listing = ROOT / "code" / "cvb_1_03.py"
    if listing.exists():
        try:
            result = subprocess.run(
                [sys.executable, str(listing)],
                capture_output=True, text=True, timeout=120,
            )
        except Exception as exc:
            failures.append(f"code listing could not be run: {exc}")
        else:
            if result.returncode != 0:
                failures.append(
                    "code listing exited non-zero: "
                    f"{result.returncode}: {result.stderr.strip()}"
                )
            else:
                out = result.stdout
                # Beacon grid sum 650 and mean 26.
                if "650.0" not in out or "26.0" not in out:
                    failures.append(
                        "code listing output does not show grid sum 650.0 and mean 26.0"
                    )
                # Blur patch outputs 32.2 / 41.1 / 54.4.
                for value in ("32.2", "41.1", "54.4"):
                    if value not in out:
                        failures.append(
                            f"code listing output does not show blur output {value}"
                        )
                # Sharpen centre 250.
                if "250." not in out:
                    failures.append(
                        "code listing output does not show sharpen centre 250"
                    )
                # SciPy convolve2d agreement check prints True.
                if "\nTrue" not in out:
                    failures.append(
                        "code listing output does not show SciPy agreement True"
                    )
    if failures:
        for f in failures:
            print("FAIL:", f)
        return 1
    print("CVB 1.03 companion material: all checks passed.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
