# CVB 1.04 — Edges and Features: The Classical Way

Course: **Computer Vision for Beginners — The Complete Course**
Module 1, Topic 4 — the last topic of Module 1, *Seeing like a machine*.

Course repository: https://github.com/ranadhir19/computer-vision-beginners-course

This topic takes the kernel answers of CVB 1.03 seriously and builds the
classical craft's vocabulary out of them: a change measured in two
directions is a gradient; a place where the gradient is strong is an
edge; a place where strong gradients run in both directions at once is
a corner; a compact region that differs from its surround is a blob;
and any number, computed from a neighbourhood, that answers a question
a task actually needs answered is a feature.

All four parts use one shared worked example: a fictional composite —
a whitewashed cottage doorway at noon, dark stone in shadow on the
left and the same stone caught by sun on the right, reduced to a 5 by 5
greyscale grid (shadow value 30, sunlit value 110; sum 1,550, mean
exactly 62), plus a corner grid (sum 970, mean 38.8) where a sunlit
step meets a sunlit wall.

## The four parts

| Part | Session | What it does |
|---|---|---|
| Part 1 | Learning Session — *Where the numbers change fast* | Seeing starts where numbers change fast. An edge answers in one direction, a corner in both, a blob against its surround, and every yes-or-no drawn from those answers is a threshold with a price on both sides. |
| Part 2 | Whiteboard — *A gradient by hand, then two Sobel kernels* | One row subtracted by hand gives gaps of 0, 0, 80, 0. The horizontal Sobel-style kernel finds the step unprompted — 320 against a vertical answer of 0 — the weak evening step earns only 80, and the corner patch earns 240 in both directions at once, magnitude 339.4. Every sum worked in full, on the board. |
| Part 3 | Coding Session — *Edges and corners in Python* | Both Sobel-style kernels run in NumPy over the doorway and corner grids, reproducing the whiteboard tables cell for cell. The threshold is drawn at 100 and the weak step vanishes; drawn at 400, even the noon step vanishes. The corner centre reads 240 and 240: read the pair, not just the magnitude. |
| Part 4 | Tutorial — *Choose the feature, name the failures* | Module 1's last exercise, in two parts: four patches to classify from their gradient pairs before any code runs, then three real tasks — a doorway measured at noon and dusk, window corners matched between two views, moths counted on bark — for each of which you choose the classical features, price the threshold, and write the failures in advance. See `exercise/exercise.md`; the reference solution is in `exercise/solution/solution.md`, in a clearly marked subfolder so the exercise can be attempted first. |

## What's in this folder

- `code/cvb_1_04.py` — the Coding Session listing, runnable as shown.
  It builds the doorway and corner grids, runs both Sobel-style kernels
  over them, combines the answers into gradient magnitudes, draws the
  threshold at three heights, and checks every whiteboard number by
  machine.
- `code/requirements.txt` — the tools note. This topic needs no library
  beyond NumPy.
- `exercise/exercise.md` — the two-part Tutorial exercise (Part A:
  predict, then run; Part B: choose features and predict failure),
  including the numeric rubric.
- `exercise/solution/solution.md` — the reference solution, clearly
  marked. Attempt the exercise first.

## Prerequisites

- CVB 1.01, CVB 1.02 and CVB 1.03 complete.
- Basic Python and NumPy arrays at Machine Learning for Beginners level.

## Cross-references

- The gradient here is used as a working recipe of differences and
  kernel answers. The gradient as a formal object, and why it points in
  the direction of fastest increase, is Mathematics for Data
  Scientists, Module 1, for learners who want the machinery.
- Corner detection beyond this topic's two-answer signature —
  dedicated corner operators and matching — is Computer Vision —
  Intermediate territory, named as such and not previewed as taught
  here.

## A note on the scenes

Every scene named in this topic is openly licensed, public, or a
fictional composite, and is named as such; the doorway scene is a
fictional composite. All material in this folder is original to this
course.
