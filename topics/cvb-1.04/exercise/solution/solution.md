# CVB 1.04 — Reference Solution

**REFERENCE SOLUTION — read this only after you have attempted the
exercise in `../exercise.md`.** This file is the worked answer set for
the CVB 1.04 Tutorial exercise. It is discussed on screen only after
learners have been told to stop and write.

## Part A — predict, then run

- **Patch 1 (flat 70s):** answers 0 and 0, magnitude 0 — flat; both
  kernels sum to zero, so any flat patch at any brightness gives this
  verdict.
- **Patch 2:** horizontal answer 320 (minus 30 plus 110 is 80, doubled
  in the middle row: 80 plus 160 plus 80), vertical 0, magnitude 320 —
  vertical edge.
- **Patch 3:** horizontal 0, vertical 320 (the same arithmetic turned
  on its side), magnitude 320 — horizontal edge.
- **Patch 4:** this is the corner grid's centre patch — horizontal
  240, vertical 240, magnitude 339.4 — corner.

Patches 2 and 4 are the discussion point: magnitudes 320 and 339.4 are
close, the *pairs* are unmistakably different kinds of answer. The
classification never needed the magnitude alone: two patches can share
a large magnitude and be different kinds of thing — the step at 320 and
0, the corner at 240 and 240 — and a pipeline that keeps only the
combined strength has deleted the distinction its next step needed.

## Part B — choose and predict failure

### 1. The doorway, twice

- **Features:** the horizontal gradient (the step is vertical, so the
  change runs left-to-right) with its magnitude; the vertical gradient
  kept as a control, since a rising vertical answer would warn that
  the scene, not the edge, has changed.
- **Threshold stance:** split by condition — a threshold near 100
  keeps the noon answer of 320 and would delete the dusk answer, whose
  weak-step analogue in this topic measures 80; the dusk set needs the
  lower line and accepts more texture false alarms as the stated
  price, inspected by eye because the survey is small.
- **Predicted failures:** (1) dusk and overcast light compress the
  step's contrast, so any single fixed threshold fails one condition
  or the other — a property of a feature defined on brightness
  differences; (2) a shadow cast across the doorway creates a second,
  stronger gradient that is a real edge and not the step — detection
  is not identification, and the feature cannot distinguish them.

### 2. The window corners

- **Features:** corner responses — neighbourhoods where both gradient
  answers are strong — at the window's four frame junctions, with the
  pair of answers (not magnitude alone) as the recorded feature.
- **Threshold stance:** high, accepting a missed weak corner over
  false corners, because a false match corrupts the size estimate
  while a missing corner merely fails that photograph.
- **Predicted failures:** (1) occlusion — a curtain, plant or
  reflection covering a junction removes the two-direction change the
  feature is defined on; (2) viewpoint — from a sufficiently oblique
  angle the frame's corner is foreshortened and one direction's change
  is spread over many squares, weakening that answer below any
  threshold set for the frontal view.

### 3. The moth count

- **Features:** a blob response — centre against surround — in
  brightness, *plus* the same question asked in a colour channel from
  CVB 1.02, because the moths are defined as pale, not merely bright.
- **Threshold stance:** low, with each candidate inspected, because a
  missed moth undercounts silently while a false candidate costs only
  an inspection.
- **Predicted failures:** (1) camouflage — a moth whose brightness and
  colour match its local bark surround gives the
  centre-against-surround question nothing to answer, by definition;
  (2) mottling — bark patches that differ from their own surrounds
  exactly as a moth does produce false candidates no threshold
  separates, because the feature holds no information about shape or
  texture beyond the surround comparison.

## How this is graded

Grading follows the numeric rubric printed with the exercise (100
points, four quarters of 25, pass mark 70, no section below 10,
honesty override, per-section redo routing): the patch predictions
match the runs or each mismatch is reconciled in writing (conceptual
understanding and implementation), the threshold stance is stated as a
priced trade-off and the failure lists are written as predictions tied
to feature properties rather than discovered excuses (honesty), and
each feature choice names the decision it serves in language a
non-specialist could act on (communication).

One closing note the whole module rests on: failures of classical
features are not surprises. They are the definition, applied to a
harder scene — a brightness-gradient feature cannot survive the light
that defines its answers being withdrawn, a corner cannot be matched
where a curtain has covered it, and a centre-against-surround question
cannot find a moth whose surround it matches.
