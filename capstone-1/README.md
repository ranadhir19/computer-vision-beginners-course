# Capstone 1 — See It, Filter It

Module 1 capstone for **Computer Vision for Beginners — The Complete Course**
(The Architect's AI Workshop).

Course repository: https://github.com/ranadhir19/computer-vision-beginners-course

## The brief

Module 1 taught four skills one at a time: read an image as an array
(CVB 1.01), choose a colour representation (CVB 1.02), compute a
convolution by hand and in code (CVB 1.03), and extract and defend
classical features (CVB 1.04). This capstone combines all four.

You are handed a small provided image set (below). Build the classical
pipeline end to end on it — load and inspect, choose representations,
design and apply filters, extract edges and simple features — and
produce a short visual report in which every output picture is
explained by the arithmetic that produced it.

Small is deliberate: every number in your report must be a number you
could, in principle, check by hand. That is what makes the report
believable.

Watch the Brief video first and write your report before watching the
Walkthrough video, whose discussion is written for a reader who
already has answers to compare.

## The provided set

All three arrays are fictional composites built for this course.
They ship as CSV arrays in `data/`, and `data/make_pngs.py` renders
them to PNGs with Pillow.

1. **The well** — `data/well_6x6.csv`: a 6 by 6 greyscale array, a
   courtyard well rim photographed from above, a bright glare row on
   top (200), shadow stone on the left (40), sunlit stone on the
   right (120), and one worn pale stone in the shadow half (90, at
   row 4, column 3 in one-based counting). Sum 3,650; mean 101.39;
   minimum 40; maximum 200. The CSV holds one image row per line,
   six comma-separated greyscale values per line.
2. **The flags** — `data/flags_4x4.csv`: a 4 by 4 colour array of
   four painted signal flags in a two-by-two arrangement: crimson
   (215, 0, 0) top left, teal-green (0, 100, 50) top right, leaf
   (30, 200, 90) bottom left, sand-yellow (240, 220, 40) bottom
   right, each colour filling a 2 by 2 block. CSV layout: one image
   row per line, with twelve comma-separated values per line —
   four pixels in left-to-right order, each pixel written as its
   three values R, G, B in that order. So the first three values are
   the first pixel's red, green and blue, the next three are the
   second pixel's, and so on.
3. **The lamp strip** — `data/lamp_strip.csv`: two colour pixels
   from a harbour warning lamp, (255, 10, 0) and (255, 0, 20),
   supplied as a single line in the same R, G, B grouping as the
   flags: six comma-separated values, the first three for the first
   pixel and the last three for the second. Two pixels is the whole
   point: with two pixels there is no neighbourhood, so this is a
   pure representation question.

## The pipeline — four stages

1. **Load and inspect:** shape, dtype, ranges, and one
   save-and-reload round trip that must come back identical.
2. **Choose representations:** for each image, state which
   representation your later stages will use, and what the rejected
   ones would have destroyed.
3. **Filter:** apply the 3 by 3 blur to the well and show the
   valid-region table.
4. **Extract:** run the horizontal Sobel-style kernel on the well,
   and report how many edge cells survive two stated thresholds —
   above 100, and at or above 300 — with the price of each threshold
   stated in one sentence.

Two further requirements:

- **Flags:** identify every boundary between flags, and state the
  representation each boundary was found in. If a boundary does not
  appear in the representation you chose first, that is not a
  failure of the capstone — failing to look in a second
  representation is.
- **Lamp strip:** convert its two pixels to hue, saturation and
  value using the library call shown in `code/capstone1_pipeline.py`
  (the standard library's `colorsys.rgb_to_hsv`, the conversion
  CVB 1.02 promised and this capstone delivers), and report the
  lamp's colour in one sentence a harbour master could act on.
  Choose the sentence carefully: there is a way of summarising two
  hues that names a colour neither pixel is, and the rubric knows it.

## The deliverable

A short visual report, written in `report-template.md`: every output
picture beside the arithmetic that produced it, the threshold prices
stated, the representation choices defended in two sentences each,
and a closing limits paragraph — what this pipeline, on this
evidence, cannot see.

## What's in this folder

- `data/well_6x6.csv`, `data/flags_4x4.csv`, `data/lamp_strip.csv` —
  the three provided arrays, values exactly as specified for this
  capstone.
- `data/make_pngs.py` — renders the CSVs to `well.png`, `flags.png`
  and `lamp_strip.png` with Pillow. Run it from this folder with
  `python3 data/make_pngs.py`.
- `starter/starter.py` — the pipeline skeleton, with the inspection
  stage completed and the remaining stages as named empty functions.
- `code/capstone1_pipeline.py` — the full reference listing. It runs
  end to end; read it after your own report is written.
- `solution/solution.md` — the reference report: the reference
  tables, the priced threshold statements, the two trap discussions
  and the reference limits paragraph.
- `report-template.md` — the visual report skeleton to copy and fill
  in.
- `validate.py` — checks this folder's material: required files,
  Python compilation, the reference listing's outputs, and the CSV
  totals. Run it with `python3 validate.py` from this folder.

## Rubric — 100 points, pass 70

Grading follows the course capstone framework: understanding,
implementation, evaluation honesty and communication, a quarter
each, 100 points in total.

| Section | Pts | What earns them |
|---|---|---|
| A. Conceptual understanding | 25 | Representations explained by what each keeps and destroys (10); the greyscale-merged boundary explained as a representation effect, not a counting error (8); hue treated as a circular quantity (7) |
| B. Correct implementation | 25 | Listing runs end to end and the round trip is asserted, not assumed (8); blur and Sobel tables match the reference values or every mismatch is reconciled in writing (10); edge counts at both stated thresholds correct (7) |
| C. Evaluation honesty | 25 | Both threshold prices stated as trade-offs (8); every boundary reported with the representation it was found in (9); limits paragraph names at least two limits the learner's own pipeline actually exhibited (8) |
| D. Communication | 25 | Every output picture explained by its arithmetic (10); representation defences in two sentences each, in plain language (8); the lamp sentence is one a non-specialist could act on (7) |

- **Pass mark: 70 of 100**, with no section below 10.
- **Honesty override:** a report that conceals a missed boundary or
  an impossible lamp colour (one the learner's own tables
  contradict) fails section C outright, and with it the capstone,
  whatever the total.
- **Redo routing:** a failing section is redone alone, not the whole
  capstone — section A redo: rewrite the two representation defences
  with the keep/destroy test applied aloud; section B redo: re-run
  the listing and reconcile each mismatched cell in writing; section
  C redo: add the missing priced statement or limits item, tied to
  the learner's own tables; section D redo: re-explain the one
  picture whose arithmetic is missing. One redo per section is
  included; the re-mark is on the redone section only.

Course repository: https://github.com/ranadhir19/computer-vision-beginners-course
