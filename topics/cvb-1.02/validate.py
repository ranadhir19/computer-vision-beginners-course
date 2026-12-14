#!/usr/bin/env python3
"""Validate the CVB 1.02 companion material for Computer Vision for Beginners — The Complete Course.
Checks: required files exist and are non-empty, Python artefacts compile,
the section 4.1 code listing runs end to end (subprocess) and its key
outputs match the production pack (weighted greyscale tomato 87, leaf
112; simple-average ordering reversal 90 vs 83; collision pair
53.8 / 54.0), the repository URL is correct, and no placeholder
markers remain. Exit 0 only when every check passes.
"""
import py_compile, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO_URL = "https://github.com/ranadhir19/computer-vision-beginners-course"
REQUIRED = [
    "README.md",
    "code/cvb_1_02.py",
    "code/requirements.txt",
    "exercise/exercise.md",
    "exercise/solution/solution.md",
    "validate.py",
]
PYTHON_FILES = ["code/cvb_1_02.py", "validate.py"]
TEXT_FILES = [
    "README.md",
    "code/requirements.txt",
    "exercise/exercise.md",
    "exercise/solution/solution.md",
]
PLACEHOLDERS = ["TODO", "TBD", "PLACEHOLDER", "Lorem ipsum", "XXX"]


def bracket_rows(text):
    """Return the integer rows printed inside [...] groups, in order."""
    rows = []
    for chunk in re.findall(r"\[([^\[\]]*)\]", text):
        nums = re.findall(r"-?\d+", chunk)
        if len(nums) == 3:
            rows.append([int(n) for n in nums])
    return rows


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
    for rel in TEXT_FILES:
        p = ROOT / rel
        if p.exists():
            text = p.read_text(encoding="utf-8")
            for marker in PLACEHOLDERS:
                if marker in text:
                    failures.append(f"placeholder marker found in {rel}: {marker}")
    readme = ROOT / "README.md"
    if readme.exists():
        if REPO_URL not in readme.read_text(encoding="utf-8"):
            failures.append("README.md does not contain the correct repository URL")

    listing = ROOT / "code" / "cvb_1_02.py"
    if listing.exists():
        with tempfile.TemporaryDirectory() as tmp:
            proc = subprocess.run(
                [sys.executable, str(listing)],
                cwd=tmp, capture_output=True, text=True, timeout=120,
            )
        if proc.returncode != 0:
            failures.append(f"code listing exited {proc.returncode}: {proc.stderr.strip()}")
        else:
            out = proc.stdout
            rows = bracket_rows(out)
            # Row order in the listing's output: tomato triple, then the
            # red, green and blue tables (3 rows each), then the weighted
            # greyscale table, then the simple-average table.
            if len(rows) < 16:
                failures.append(f"code listing printed too few table rows: {len(rows)}")
            else:
                if rows[0] != [200, 40, 30]:
                    failures.append(f"centre square (tomato) mismatch: {rows[0]}")
                grey_foliage = rows[11]       # weighted greyscale, foliage row
                average_foliage = rows[14]    # simple-average greyscale, foliage row
                if grey_foliage != [112, 87, 111]:
                    failures.append(f"weighted greyscale foliage row mismatch: {grey_foliage}")
                if grey_foliage[1] != 87:
                    failures.append(f"weighted greyscale tomato is {grey_foliage[1]}, expected 87")
                if grey_foliage[0] != 112:
                    failures.append(f"weighted greyscale leaf is {grey_foliage[0]}, expected 112")
                if average_foliage != [83, 90, 85]:
                    failures.append(f"simple-average foliage row mismatch: {average_foliage}")
                if not (average_foliage[1] == 90 and average_foliage[0] == 83):
                    failures.append(
                        "simple-average ordering reversal missing: "
                        f"tomato {average_foliage[1]} vs leaf {average_foliage[0]}, expected 90 vs 83"
                    )
            if "True" not in out:
                failures.append("save-and-reload round trip did not print True")
            for line in ("R 5 3 1", "G 1 8 0", "B 4 3 2"):
                if line not in out:
                    failures.append(f"histogram count line missing from listing output: {line}")

    # Collision pair from the pack (section 3, c05): brick red (180, 0, 0)
    # and leaf green (0, 92, 0) share one weighted greyscale, 53.8 / 54.0.
    brick = 0.299 * 180
    leaf_green = 0.587 * 92
    if round(brick, 1) != 53.8:
        failures.append(f"collision pair brick-red value is {brick:.2f}, expected 53.8")
    if round(leaf_green, 1) != 54.0:
        failures.append(f"collision pair leaf-green value is {leaf_green:.2f}, expected 54.0")

    if failures:
        for f in failures:
            print("FAIL:", f)
        return 1
    print("CVB 1.02 companion material: all checks passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
