# CVB 1.01 Tutorial Exercise — Three Mystery Arrays

Course: Computer Vision for Beginners — The Complete Course
Topic: CVB 1.01 What a computer sees — images as arrays
Part 4: Tutorial and Exercise

Print this page and work in pencil first. Code is allowed
afterwards to check your averages.

## What to do

You are given three tables of numbers — no pictures, no
captions. For each array, reconstruct the picture it must have
come from.

Work in the same four passes for all three arrays:

1. **Inspect first.** Write down the four inspection numbers —
   shape, minimum, maximum, average — before interpreting
   anything.
2. **Find the structure.** Are there bands, a pattern that
   repeats, or a single odd entry standing out?
3. **Sketch.** Shade a 5 by 5 grid with three pencils — dark,
   mid, light — rather than chasing exact values.
4. **Defend it.** Every claim in your reconstruction must point
   at specific entries. "It is bright on the right" earns
   nothing; "the last column is 255 in every row" earns
   everything.

For each array, hand in:

- (a) the four inspection numbers — shape, minimum, maximum, average;
- (b) a pencil sketch using three shades;
- (c) a written defence, every claim tied to specific entries;
- (d) for one array of your choice, a second plausible reading
  and the evidence that would decide between the two readings.

Allow about twenty minutes.

## The three arrays

```text
Array A
  0  64 128 192 255
  0  64 128 192 255
  0  64 128 192 255
  0  64 128 192 255
  0  64 128 192 255

Array B
255   0 255   0 255
  0 255   0 255   0
255   0 255   0 255
  0 255   0 255   0
255   0 255   0 255

Array C
110 110 110 110 110
110 110 110 110 110
110 110 255 110 110
110 110 110 110 110
110 110 110 110 110
```

## An honesty note before you start

Some questions a table answers, and some it only frames. If an
array honestly admits two readings, say so, and state what
extra evidence would settle it — a second picture of the same
scene, the neighbouring frames, anything with context. A
reconstruction defended with its uncertainty stated is worth
more in this course than a confident guess that happens to land.

## Rubric — 100 points

Grading follows the course assessment framework applied at
topic scale. The total is 100 points, in four sections of 25.

| Section | Pts | What earns them |
|---|---|---|
| A. Conceptual understanding | 25 | Array A read as a one-directional gradient, defended from variation across columns only (8); Array B read as a manufactured pattern, defended from perfect alternation at the two extremes (8); Array C read as one bright point in a flat field (9) |
| B. Correct implementation | 25 | Inspection numbers correct for Array A: shape 5 by 5, min 0, max 255, average 127.8 (8); for Array B: min 0, max 255, average 132.6, with thirteen 255s counted (8); for Array C: min 110, max 255, average 115.8 (9) |
| C. Evaluation honesty | 25 | A second plausible reading stated for the chosen array (13); the evidence that would decide between the two readings named, such as a neighbouring frame or a second picture of the same scene (12) |
| D. Communication | 25 | Three-shade pencil sketches match the tables entry by entry (10); every claim in the defence tied to specific entries, not to a general impression (10); the defence is followable by a non-specialist (5) |

- **Pass mark: 70 of 100**, with no section below 10.
- **Honesty override:** presenting Array C as decided when the
  numbers cannot decide it, or citing an entry that is not in
  the table, fails section C outright, and with it the
  exercise, whatever the total.
- **Redo routing:** a failing section is redone alone, not the
  whole exercise.
  - Section A redo: re-read the one array whose reading was
    wrong, aloud, from its entries.
  - Section B redo: recompute the four inspection numbers for
    the arrays whose numbers were wrong and show the working.
  - Section C redo: add the missing second reading or the
    missing deciding evidence for one array.
  - Section D redo: rewrite the one defence whose claims are
    not tied to entries.
  - One redo per section is included; the re-mark is on the
    redone section only.

## After you have finished

Only then read the reference solution, in the `solution`
subfolder of this exercise folder. Checking a reconstruction
you have written is practice at seeing; reading the solution
first is only practice at checking.
