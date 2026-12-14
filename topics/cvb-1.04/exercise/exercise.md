# CVB 1.04 — Tutorial Exercise: Choose the Features, Name the Failures

Topic: CVB 1.04 Edges and Features — the Classical Way (Module 1, Seeing
like a machine). This is the last exercise of Module 1, before Capstone 1.

Work pencil first. Thirty minutes. The Coding Session listing
(`../code/cvb_1_04.py`) is in this repository for the running
afterwards, and none of the marks are for the running.

The reference solution is in `solution/solution.md`, in a clearly
marked subfolder. Attempt the exercise first, then read it.

## Part A — predict, then run

Four 3 by 3 patches. For each: predict the horizontal Sobel-style
answer, the vertical answer, the magnitude (to one decimal place where
it is not a whole number), and the classification — flat, vertical
edge, horizontal edge, or corner. Then run each patch through the
coding session's `apply_kernel` with both kernels and reconcile every
mismatch in one written sentence.

```
Patch 1          Patch 2          Patch 3          Patch 4
70  70  70       30  30  110      30  30  30       10  10  10
70  70  70       30  30  110      30  30  30       10  90  90
70  70  70       30  30  110      110 110 110      10  90  90
```

## Part B — choose and predict failure

For each pair below: (1) state the classical features you would
extract and the question each answers; (2) state your threshold
stance — low, high, or split by condition — and the price you accept
with it; (3) write the two failures you predict first, each tied to a
property of the chosen feature.

1. **The doorway, twice.** Measure the position of the cottage
   doorway's step edge in photographs taken at noon and at dusk, with
   the same camera, for a renovation survey.
2. **The window corners.** Match the four corners of a cottage window
   between two photographs of the front taken from different
   positions, so the window's size can be estimated.
3. **The moth count.** Count pale moths resting on mottled bark in
   close-up photographs, for a school field survey.

## Numeric rubric

100 points, four quarters of 25, pass mark 70, an honesty override,
and redo routing per section.

| Section | Pts | What earns them |
|---|---|---|
| A. Conceptual understanding | 25 | Part A classifications correct with the answer pair, not magnitude alone, as the evidence: flat (7), vertical edge (6), horizontal edge (6), corner (6); Part B feature choices answer a named question for each task, credited inside section B |
| B. Correct implementation | 25 | Part A predicted pairs and magnitudes match the runs: 0 and 0, magnitude 0; 320 and 0, magnitude 320; 0 and 320, magnitude 320; 240 and 240, magnitude 339.4 (13); Part B threshold stance stated for each of the three tasks as low, high or split by condition (12) |
| C. Evaluation honesty | 25 | The price accepted with each threshold stance stated as a trade-off (10); two predicted failures per task, each tied to a property of the chosen feature rather than to bad luck — six in total (15) |
| D. Communication | 25 | Every Part A mismatch reconciled in one written sentence naming the slip (10); each Part B feature choice names the decision it serves, in language a non-specialist could act on (15) |

- **Pass mark: 70 of 100**, with no section below 10.
- **Honesty override:** a prediction quietly edited after the run to
  match it, or a failure list written as excuses discovered afterwards
  instead of predictions tied to the feature, fails section C
  outright, and with it the exercise, whatever the total.
- **Redo routing:** a failing section is redone alone, not the whole
  exercise — section A redo: reclassify the patches that were misread,
  from their answer pairs aloud; section B redo: re-predict the
  mismatched patch tables before re-running them, or restate the
  missing threshold stance; section C redo: add the missing priced
  trade-off or the missing predicted failure, tied to the feature's
  property; section D redo: write the missing reconciliation sentence
  or re-explain the one feature choice whose decision is unnamed. One
  redo per section is included; the re-mark is on the redone section
  only.
