# CVB 1.02 — Colour and Channels

Course: **Computer Vision for Beginners — The Complete Course**
(The Architect's AI Workshop)
Module 1, Topic 2: Colour and channels

Course repository: https://github.com/ranadhir19/computer-vision-beginners-course

## What this topic teaches

CVB 1.01 ended with one table per picture. CVB 1.02 puts the colour
back and asks what the three tables each know. By the end of the four
parts you can split a colour image into its red, green and blue
channel tables and recombine them, compute a weighted greyscale
conversion by hand and say exactly what information it discards,
describe a colour the HSV way (hue, saturation, value) and say when
that description serves a task better than RGB, read a per-channel
histogram, and — the topic's real skill — choose a representation
for a stated vision task and defend the choice from the evidence in
the channels.

All four parts use one shared worked example: a fictional-composite
orchard gate at midday, reduced to a 3 by 3 colour patch whose centre
square, the triple (200, 40, 30), is a ripe tomato among leaves.

## The four parts

| Part | Title | What it covers |
|---|---|---|
| Part 1 — Learning Session | Colour and Channels — Three Tables in Every Picture | The same orchard scene four ways: full colour, brightness only, and each channel alone. Removing colour merges a brick red and a leaf green into the same grey; keeping colour finds the ripe tomato in a single comparison per square. |
| Part 2 — Whiteboard | Greyscale Is an Opinion | Splitting, weighing and recombining by hand on the 3 by 3 patch. The weighted greyscale gives the tomato 87 and the leaf 112; a plain average reverses that order at 90 against 83. Plus the collision pair and colours described by hue. |
| Part 3 — Coding Session | Channels in Python — Split, Convert, Count | The whiteboard's patch rebuilt in NumPy and Pillow and made to prove it agrees with the pencil: the three channel tables, both greyscale recipes, a colour save and reload checked entry for entry, and per-channel band-counts. The runnable listing is in `code/`. |
| Part 4 — Tutorial | Choose the Representation | Four tasks and no code: a tomato sorting line, a painted-sign reader, a shell counter, and a red warning lamp. For each, choose the representation and defend the choice in exactly two sentences. The exercise, its rubric and the reference solution are in `exercise/`. |

## What's in this folder

- `code/cvb_1_02.py` — the Coding Session listing, runnable as shown.
- `code/requirements.txt` — the tools the listing needs.
- `exercise/exercise.md` — the four-task Tutorial exercise, with its
  100-point grading rubric.
- `exercise/solution/solution.md` — the reference solution. Attempt
  the exercise first; the solution is kept in its own subfolder for
  exactly that reason.

## Prerequisites

- CVB 1.01 complete (images as arrays, the save-and-reload check).
- Basic Python and NumPy arrays at Machine Learning for Beginners
  level (or that course taken alongside this one).

## Cross-reference

The weighted sum in this topic is used as a recipe with stated
weights (0.299 for red, 0.587 for green, 0.114 for blue — the standard
luminance weights, a human convention, not a law of nature). Why
weights can encode a sensitivity curve is machinery from
**Mathematics for Data Scientists, Module 1**, for learners who want
to go deeper than the recipe.

## A note on the numbers

Every derived number in this topic was computed by running the
arithmetic, not asserted: the weighted greyscale table (tomato 87,
leaf 112), the simple-average table (tomato 90, leaf 83 — the two
recipes disagree about the ordering, and the disagreement is the
lesson), the collision pair (a brick red of (180, 0, 0) and a leaf
green of (0, 92, 0) share a weighted greyscale of 53.8 and 54.0),
the hue positions (tomato about 4 degrees, sky 210, leaf 125, sand
45), and the per-channel histogram counts (red 5-3-1, green 1-8-0,
blue 4-3-2). The code listing was run end to end and its printed
output matches the whiteboard's tables exactly.
