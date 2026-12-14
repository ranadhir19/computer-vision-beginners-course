# CVB 1.03 — Filtering and Convolution: By Hand, Then in Code

Course: Computer Vision for Beginners — The Complete Course
Channel: The Architect's AI Workshop
Module 1: Seeing like a machine
Topic: CVB 1.03 Filtering and convolution — by hand, then in code

Course repository: https://github.com/ranadhir19/computer-vision-beginners-course

This folder holds the companion material for topic CVB 1.03.
In this topic a square is judged by its neighbours for the
first time: the output at each position is a weighted average
over the small neighbourhood around it, and the weights —
written down as a small grid called a kernel — are a question
the picture is asked at every position.

The shared worked example is a fictional composite: a beacon
lamp on a garden wall at dusk — a dim wall, a soft ring of
glow, one bright heart. Reduced to numbers, it is a 5 by 5
greyscale grid with surround 10, glow ring 50 and centre 90.
The grid sums to 650, so its mean is exactly 26.

## The four parts

- **Part 1 — Learning Session: Ask the Neighbours.**
  Averaging outvotes a lone sensor freckle and softens an
  edge in the same motion; sharpening pays whatever stands
  out; an edge question throws every flat region away and
  keeps the outline. Four kernels, four questions, one
  mechanism — and a kernel's sum, checkable in seconds,
  predicts what it does to flatness.
- **Part 2 — Whiteboard: One Convolution, Every Cell.**
  The beacon as 25 numbers and the blur kernel worked in
  full: patch sums of 290, 370 and 490, each over 9, filling
  all nine output cells — 32.2, 41.1 and 54.4 — plus one
  sharpen cell earned the same way (the heart scores 250),
  and the border confronted honestly: shrink, pad, or copy
  the edge, each with its price named.
- **Part 3 — Coding Session: Convolution in Python.**
  The whiteboard's slide written as an explicit loop in
  NumPy so the mechanism stays visible, then checked against
  SciPy's convolve2d — agreement, entry for entry. The blur
  and sharpen tables reproduce the pencil's exactly, and zero
  padding keeps the five-by-five shape at the price the
  whiteboard named: corners taxed down to 9 by neighbours
  that were never photographed.
- **Part 4 — Tutorial: Design a Kernel.**
  One brief, no kernel provided: make vertical edges glow
  and flat areas vanish, on a step grid of 20s and 80s.
  State the question, fix the sum, place the weights,
  predict all nine outputs — then run and reconcile.

## What is in this folder

- `code/cvb_1_03.py` — the Coding Session listing, runnable
  as shown: the beacon grid, a hand-written convolution
  loop, the blur and sharpen kernels, a check against
  SciPy's convolve2d, and the zero-padded blur.
- `code/requirements.txt` — a short note naming the tools
  the listing uses.
- `exercise/exercise.md` — the Tutorial exercise page: the
  step-grid design brief, with its numeric grading rubric.
- `exercise/solution/solution.md` — the reference solution,
  in a clearly marked subfolder so the exercise can be
  attempted first. Read it only after you have written your
  own prediction.

## Prerequisites

- CVB 1.01 complete: images as arrays, greyscale values,
  brightness and contrast, and why integer storage can wrap.
- CVB 1.02 complete: colour channels, greyscale conversion,
  and histograms.
- Basic Python and NumPy arrays at Machine Learning for
  Beginners level: building an array, reading its shape,
  sum and mean, and slicing a small patch out of a grid.

No other background is assumed. Every concept in this topic
is shown on an actual image or grid before it is formalised.

## Cross-reference

The weighted average over a neighbourhood in this topic is
used as a working recipe. Convolution as a formal linear
operation, and why the kernel flip exists in the
mathematical definition, is Mathematics for Data Scientists,
Module 1, for learners who want the machinery.

In this topic's code, `apply_kernel` performs the
non-flipping slide used across the imaging world. The strict
mathematical convolution flips its kernel first. For the
symmetric blur and sharpen kernels used here the two give
identical answers, which is exactly why the SciPy
convolve2d agreement check in the listing is valid for
those kernels.

## Scenes and sources

All scenes in this topic are openly licensed, public, or
fictional composites, named as such; the beacon scene is a
fictional composite. The blur, sharpen and edge kernels and
the convolution operation are standard published techniques,
used as facts and named as conventions. All other material
in this folder — the beacon and step grids, the exercise and
its reference solution — is original to this course.
