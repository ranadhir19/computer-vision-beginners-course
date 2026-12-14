#!/usr/bin/env python3
"""Validate the Capstone 1 companion material for Computer Vision for Beginners.

Checks: required files exist and are non-empty, Python artefacts compile,
the reference pipeline listing runs end to end (in a temporary directory)
and its key outputs match the capstone specification, the CSV values
re-sum to the specified totals, both planted-trap greyscale values are 64,
the repository URL is in the README, and no placeholder markers remain.
Exit 0 only when every check passes.
"""
import py_compile
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/computer-vision-beginners-course"
REQUIRED = [
    "README.md",
    "data/well_6x6.csv",
    "data/flags_4x4.csv",
    "data/lamp_strip.csv",
    "data/make_pngs.py",
    "starter/starter.py",
    "code/capstone1_pipeline.py",
    "solution/solution.md",
    "report-template.md",
    "validate.py",
]
PYTHON_FILES = [
    "data/make_pngs.py",
    "starter/starter.py",
    "code/capstone1_pipeline.py",
    "validate.py",
]
MARKDOWN_FILES = ["README.md", "solution/solution.md", "report-template.md"]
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

    # CSV values re-sum to the specified totals.
    well = flags = lamp = None
    try:
        well = np.loadtxt(ROOT / "data/well_6x6.csv", delimiter=",", dtype=int)
        if well.shape != (6, 6):
            failures.append(f"well CSV shape is {well.shape}, expected (6, 6)")
        if int(well.sum()) != 3650:
            failures.append(f"well CSV sum is {int(well.sum())}, expected 3650")
        if round(float(well.mean()), 2) != 101.39:
            failures.append(
                f"well CSV mean is {round(float(well.mean()), 2)}, expected 101.39"
            )
    except Exception as exc:
        failures.append(f"could not parse data/well_6x6.csv: {exc}")

    try:
        flags = np.loadtxt(ROOT / "data/flags_4x4.csv", delimiter=",", dtype=int)
        if flags.shape != (4, 12):
            failures.append(f"flags CSV shape is {flags.shape}, expected (4, 12)")
        if int(flags.sum()) != 4740:
            failures.append(f"flags CSV sum is {int(flags.sum())}, expected 4740")
    except Exception as exc:
        failures.append(f"could not parse data/flags_4x4.csv: {exc}")

    try:
        lamp = np.loadtxt(ROOT / "data/lamp_strip.csv", delimiter=",", dtype=int)
        if lamp.shape != (6,):
            failures.append(f"lamp CSV shape is {lamp.shape}, expected (6,)")
        if int(lamp.sum()) != 540:
            failures.append(f"lamp CSV sum is {int(lamp.sum())}, expected 540")
    except Exception as exc:
        failures.append(f"could not parse data/lamp_strip.csv: {exc}")

    # Both planted-trap greyscale values are 64 (from the CSV values).
    if flags is not None and flags.shape == (4, 12):
        weights = np.array([0.299, 0.587, 0.114])
        pixels = flags.reshape(4, 4, 3).astype(float)
        grey = np.round(pixels @ weights).astype(int)
        crimson_grey = int(grey[0, 0])
        teal_grey = int(grey[0, 2])
        if crimson_grey != 64:
            failures.append(f"crimson greyscale is {crimson_grey}, expected 64")
        if teal_grey != 64:
            failures.append(f"teal-green greyscale is {teal_grey}, expected 64")
        if not bool((grey[:2] == 64).all()):
            failures.append("flags greyscale top two rows are not uniformly 64")

    # The reference pipeline listing runs and its key outputs match.
    pipeline = ROOT / "code/capstone1_pipeline.py"
    if pipeline.exists():
        try:
            with tempfile.TemporaryDirectory() as tmp:
                result = subprocess.run(
                    [sys.executable, str(pipeline)],
                    cwd=tmp,
                    capture_output=True,
                    text=True,
                    timeout=120,
                )
            if result.returncode != 0:
                failures.append(
                    f"pipeline listing exited {result.returncode}: "
                    f"{result.stderr.strip()[-500:]}"
                )
            else:
                out = result.stdout
                expected_fragments = [
                    "well sum, mean: 3650 101.39",
                    "well round trip identical: True",
                    "red channel, top row: [215, 215, 0, 0]",
                    "lamp hues: [2.4, 355.3]",
                    "edge cells above 100: 8",
                    "edge cells at or above 300: 3",
                ]
                for fragment in expected_fragments:
                    if fragment not in out:
                        failures.append(
                            f"pipeline output missing expected fragment: {fragment!r}"
                        )
        except Exception as exc:
            failures.append(f"could not run pipeline listing: {exc}")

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

    if failures:
        for failure in failures:
            print("FAIL:", failure)
        return 1
    print("Capstone 1 companion material: all checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
