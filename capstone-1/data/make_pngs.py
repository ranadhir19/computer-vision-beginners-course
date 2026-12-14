#!/usr/bin/env python3
"""Render the Capstone 1 provided arrays from CSV to PNG with Pillow.

Run from the capstone-1 folder:

    python3 data/make_pngs.py

Writes data/well.png (6 by 6, greyscale), data/flags.png (4 by 4,
colour) and data/lamp_strip.png (2 by 1, colour), beside the CSVs.

CSV layouts (also documented in the capstone README):
- well_6x6.csv: one image row per line, six greyscale values per line.
- flags_4x4.csv: one image row per line, twelve values per line —
  four pixels left to right, each as R, G, B.
- lamp_strip.csv: one line of six values — two pixels, each as
  R, G, B.
"""
from pathlib import Path

import numpy as np
from PIL import Image

DATA = Path(__file__).resolve().parent


def load_csv(name):
    return np.loadtxt(DATA / name, delimiter=",", dtype=np.uint8)


def main():
    well = load_csv("well_6x6.csv")
    Image.fromarray(well, mode="L").save(DATA / "well.png")

    flags = load_csv("flags_4x4.csv").reshape(4, 4, 3)
    Image.fromarray(flags, mode="RGB").save(DATA / "flags.png")

    lamp = load_csv("lamp_strip.csv").reshape(1, 2, 3)
    Image.fromarray(lamp, mode="RGB").save(DATA / "lamp_strip.png")

    print("wrote well.png, flags.png, lamp_strip.png in", DATA)


if __name__ == "__main__":
    main()
