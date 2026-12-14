# Capstone 1 — Reference Report: See It, Filter It

The reference solution to Capstone 1, run on the same provided set
as the Brief. Every number below comes from
`code/capstone1_pipeline.py`, run end to end. Compare as you read:
wherever your number differs from the one here, one of the two is
wrong in a way arithmetic can settle — settle it before moving on.

Course repository: https://github.com/ranadhir19/computer-vision-beginners-course

## 1. Inspection

- The well loads as shape 6 by 6, dtype uint8, sum 3,650, mean
  101.39, minimum 40, maximum 200 — and the save-and-reload round
  trip comes back identical, which the listing asserts rather than
  assumes.
- The flags load as shape 4 by 4 by 3, dtype uint8.
- The lamp strip is two pixels, (255, 10, 0) and (255, 0, 20), and
  no shape worth the name, which is itself the first clue about it:
  with two pixels there is no neighbourhood, so nothing from the
  filtering or edge topics can touch it; it is a pure
  representation question.

## 2. The well, blurred — valid-region table

The 3 by 3 blur (each output cell is the sum of its 3 by 3 patch
divided by 9), valid region only, one decimal place:

| 93.3 | 111.1 | 128.9 | 146.7 |
| 45.6 | 72.2 | 98.9 | 120.0 |
| 45.6 | 72.2 | 98.9 | 120.0 |
| 45.6 | 72.2 | 98.9 | 120.0 |

The table runs from 93.3 at the glare boundary down to a flat 120.0
in the sunlit interior. The pale worn stone, the single 90, is
smoothed into its neighbours so thoroughly that the blurred table
shows no trace of it. A blur is an opinion that neighbours agree; a
one-cell feature is exactly what that opinion deletes. Remember
that when the edge table below finds the stone the blur removed.

## 3. The well, edges — Sobel-x valid-region table

The horizontal Sobel-style kernel (left column weighted -1, -2, -1;
right column weighted 1, 2, 1), valid region only:

| 0 | 240 | 240 | 0 |
| 50 | 320 | 270 | 0 |
| 100 | 320 | 220 | 0 |
| 50 | 320 | 270 | 0 |

The step between shadow and sun answers 320 down the middle
columns, the glare row answers 240, and the worn stone bends its
local answers to 270 and 220 — present, but weakened, because the
stone narrows the step the kernel straddles.

Counted honestly: **eight of the sixteen valid cells sit above a
threshold of 100, and only three survive at or above 300.**

**The priced threshold statements:**

- At a threshold of 300 you keep the main step and lose the glare
  boundary's full extent and every trace of the stone.
- At a threshold of 100 you keep all three — the main step, the
  glare boundary and the stone — and accept that texture you have
  not inspected will also pass.

Neither threshold is the right answer. The priced statement is the
answer.

## 4. The flags — weighted greyscale table and trap 1

Weighted greyscale uses the standard luminance weights 0.299,
0.587 and 0.114 for red, green and blue (a standard published
definition, named as a fact). The flags as weighted greyscale,
rounded:

| 64 | 64 | 64 | 64 |
| 64 | 64 | 64 | 64 |
| 137 | 137 | 205 | 205 |
| 137 | 137 | 205 | 205 |

### Trap 1 — the boundary that is not there (in greyscale)

In weighted greyscale the top two rows read 64, 64, 64, 64 — one
flat field. Crimson is 64.28 before rounding (215 × 0.299);
teal-green is 64.40 before rounding (0 × 0.299 + 100 × 0.587 +
50 × 0.114); **both round to the weighted greyscale value 64**, so
the conversion this course taught as the default throws the
boundary between the crimson and teal-green flags away to within a
rounding error.

In the red channel the same top row reads **215, 215, 0, 0** — the
boundary, unmissable. In hue the two squares sit at **0 degrees**
(crimson: hue 0.0, saturation 1.0, value 0.843) and **150 degrees**
(teal-green: hue 150.0, saturation 1.0, value 0.392), as different
as colours get.

If your report found three flags, your pipeline was not careless;
it was faithful to a representation that had already decided the
question. The fix is procedural, and it is the module in one line:
before reporting what an image contains, ask what your
representation cannot contain.

## 5. The lamp strip — and trap 2

The library conversion (the standard library's
`colorsys.rgb_to_hsv`, as run in `code/capstone1_pipeline.py`)
gives the two lamp pixels hues of **2.4 degrees** and **355.3
degrees**: both are reds, one a breath to the orange side of pure
red, one a breath to the magenta side.

### Trap 2 — the hue that wraps

Their **ordinary arithmetic mean is (2.4 + 355.3) / 2 = 178.8
degrees — a cyan-green neither pixel is anywhere near**. That mean
names a colour neither pixel is, and it is the one answer the
rubric marks as a failure of understanding however neatly it is
computed, because hue is a circle: 355 degrees is not far from
zero, it is next to it. Averages of angles must travel the short
way round the circle, or not be taken at all.

**The reference sentence:** the lamp is red, sampled at two
moments a few degrees either side of pure red.

## 6. Limits — the reference paragraph

This pipeline cannot see a boundary its chosen representation has
merged; it cannot see a one-cell feature after a blur; it cannot
summarise a circular quantity with a straight average; and on
arrays this small it cannot tell a worn stone from a sensor
blemish — that last one is stated, not solved, because naming the
limit is the deliverable. If your limits paragraph names the traps
your report actually fell into, it is worth more than a clean
report that names none: the honesty quarter is graded on exactly
that.

## 7. Scoring reminder

Score your report against the rubric in the capstone README
before comparing further: 100 points, 70 to pass, no section below
10, the honesty override, and per-section redo routing. A redone
section targets that section only, never the whole capstone.
