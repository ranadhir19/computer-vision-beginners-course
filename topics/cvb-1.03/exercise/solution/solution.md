# CVB 1.03 Tutorial Exercise — Reference Solution

REFERENCE SOLUTION — read this only after you have written
your own design and predictions for the exercise in
`../exercise.md`. It is kept in this separate subfolder so
the exercise can be attempted first.

Course: Computer Vision for Beginners — The Complete Course
Topic: CVB 1.03 Filtering and convolution — by hand, then in code

Course repository: https://github.com/ranadhir19/computer-vision-beginners-course

Other kernels earn full marks if they meet the three stated
conditions and the predictions are right. This is one valid
answer, worked in full.

## Design

One valid kernel: every row is minus 1, 0, 1 —

```
-1  0  1
-1  0  1
-1  0  1
```

The question it asks: *how much brighter is this
neighbourhood's right side than its left side?*

Its sum is 0, which guarantees condition (a): any flat
neighbourhood, at any brightness, returns 0 — verified on a
flat grid of 40s, which returns 0 under this kernel, 40
under the blur and 40 under the sharpen, exactly as their
sums of 1 promise.

Condition (c) holds because each column is constant down its
length: a purely top-to-bottom change multiplies equal
weights and cancels in the sum.

Note on which operation the code performs: the coding
session's `apply_kernel` performs the non-flipping slide.
This kernel is not symmetric left to right, so if you check
it against a library convolution that flips its kernel,
check which operation the tool performs before trusting the
comparison.

## Predict, then run — the edge kernel on the step grid

The valid output is

```
  0  180  180
  0  180  180
  0  180  180
```

Worked once in full: the first output patch is all 20s, so
every product cancels to 0. A straddling patch holds 20s in
its left column and 80s in its right: each row contributes
minus 20 plus 80, which is 60, and three rows give 180. Both
straddling output columns earn 180 because the 3-wide kernel
overlaps the step from two centred positions — the output
marks the *neighbourhoods* containing the change. An output
number belongs to a neighbourhood, not to a square.

## The control — blur on the step grid

The valid output is 20, 40, 60 in every row: the patch fully
left of the step averages 20; a straddling patch holds six
20s and three 80s (sum 360, over 9 is 40) or three 20s and
six 80s (sum 540, over 9 is 60).

The blur converts the step into a ramp and cannot localise
it, because an average reports the typical level of a
neighbourhood and a level is not a location.

## The direction check — the edge kernel on the beacon grid

The valid output is

```
120    0  -120
160    0  -160
120    0  -120
```

The centre column is 0 because the beacon is left-right
symmetric: every patch centred on the middle has equal
brightness on both sides. The left outputs are positive
(dark to bright, wall to glow) and the right outputs
negative (bright to dark): the sign reports the direction
of the change, and clipping this table for display would
discard the entire right-hand edge.

A negative answer is not an error; it is the question
reporting a direction. It only looks like an error when the
answer is forced into a picture, where clipping throws the
negative half of the evidence away. An answer that reports
magnitudes while conceding the discarded direction earns
full marks; one that never notices the negatives existed
does not.

## How this is graded

Grading follows the numeric rubric published with the
exercise in `../exercise.md`: 100 points in four sections of
25 — conceptual understanding, correct implementation,
evaluation honesty, and communication — with a pass mark of
70, no section below 10, the honesty override, and
per-section redo routing stated there.
