# CVB 1.03 Tutorial Exercise — Design the Kernel

Course: Computer Vision for Beginners — The Complete Course
Topic: CVB 1.03 Filtering and convolution — by hand, then in code
Part 4: Tutorial

Course repository: https://github.com/ranadhir19/computer-vision-beginners-course

Work pencil first. Prediction comes before running: a kernel
you cannot predict on a small grid is a kernel you do not yet
understand, whatever it does to a photograph. Allow about
25 minutes. None of the marks are for the running itself —
they are for the design, the prediction, and the
reconciliation.

The design method, in four steps:

1. State the question in one sentence — what should the
   output number mean?
2. Demand the flat test — decide what a perfectly flat
   neighbourhood must return, and let that fix your kernel's
   sum: the flat value itself means sum one, zero means
   sum zero.
3. Place the weights — positive where the question wants
   more of something, negative where it wants less, zero
   where it does not care — keeping the pattern as small as
   the question allows.
4. Predict the full output on the test grid, cell by cell,
   before running anything, and write the prediction down
   where you cannot quietly edit it afterwards.

## The step grid

The test grid is a step: three columns of 20s, then two
columns of 80s, the same in every row — a wall meeting a lit
doorway, reduced to numbers. All five rows are identical:

```
20  20  20  80  80
20  20  20  80  80
20  20  20  80  80
20  20  20  80  80
20  20  20  80  80
```

## Tasks

1. **Design.** Write a 3 by 3 kernel that (a) returns 0 on
   any perfectly flat neighbourhood, (b) answers strongly
   where brightness changes from left to right, and (c) does
   not answer to changes from top to bottom. State, in one
   sentence, the question your kernel asks, and state its
   sum and what the sum guarantees.
2. **Predict, then run.** Predict the full 3 by 3 valid
   output of your kernel on the step grid, cell by cell,
   before running any code. Then run it with the coding
   session's `apply_kernel` (in `../code/cvb_1_03.py`) and
   reconcile: every cell where prediction and run differ
   gets one written sentence naming the arithmetic or
   reasoning slip.
3. **The control.** Predict, then run, the box-blur kernel's
   valid output on the same step grid, and write two
   sentences: what the blur did to the step, and why no
   averaging kernel could have pointed at the step's
   location.
4. **The direction check.** Run your kernel on the CVB 1.03
   beacon grid (the 5 by 5 grid from the topic: surround 10,
   glow ring 50, centre 90) and report the full valid output,
   including any negative entries, with one sentence on what
   the sign of an answer means.

The reference solution is in `solution/solution.md`, in a
separate subfolder so this exercise can be attempted first.
Do not read it until your predictions are written down.

## Numeric rubric

100 points, four quarters of 25, pass mark 70, an honesty
override, and redo routing per section.

| Section | Pts | What earns them |
|---|---|---|
| A. Conceptual understanding | 25 | The designed kernel meets all three stated conditions — zero on flat, strong on left-to-right change, silent on top-to-bottom change (13); the kernel's sum stated and what the sum guarantees correctly explained (6); the kernel's one-sentence question is the question the arithmetic actually asks (6) |
| B. Correct implementation | 25 | Predicted step-grid table matches the run — 0, 180, 180 in every row for the reference kernel, or the equivalent table for the learner's own valid kernel (10); the blur control table 20, 40, 60 predicted and run (7); the beacon direction-check table reported in full, negatives included: 120, 0, minus 120 / 160, 0, minus 160 / 120, 0, minus 120 for the reference kernel (8) |
| C. Evaluation honesty | 25 | Every cell where prediction and run differ reconciled in one written sentence naming the slip (13); the sign of an answer explained as the direction of the change, and the cost of clipping negatives for display stated (12) |
| D. Communication | 25 | The two control sentences state what the blur did to the step and why no averaging kernel can point at the step's location (13); the one-sentence kernel question is a sentence a non-specialist could act on (12) |

- **Pass mark: 70 of 100**, with no section below 10.
- **Honesty override:** a prediction quietly edited after
  the run to match it, or a direction-check table reported
  with its negative entries removed, fails section C
  outright, and with it the exercise, whatever the total.
- **Redo routing:** a failing section is redone alone, not
  the whole exercise — section A redo: redesign the kernel
  against the three conditions and re-derive its sum;
  section B redo: re-predict the one table that mismatched,
  cell by cell, before re-running it; section C redo: write
  the missing reconciliation sentences, one per mismatched
  cell; section D redo: rewrite the control sentences or the
  kernel question. One redo per section is included; the
  re-mark is on the redone section only.
