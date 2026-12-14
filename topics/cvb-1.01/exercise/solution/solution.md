# SOLUTION — CVB 1.01 Tutorial Exercise: Reference Solution

> **This is the solution folder.** Do not read this file until
> you have written and defended your own three reconstructions
> from `../exercise.md`. The exercise is practice at seeing;
> this file is for checking afterwards.

Course: Computer Vision for Beginners — The Complete Course
Topic: CVB 1.01 What a computer sees — images as arrays
Part 4: Tutorial and Exercise — reference solution

Grading follows the 100-point rubric printed with the exercise:
reconstruction correctness and defence quality (conceptual
understanding), the four inspection numbers computed correctly
(implementation), stated uncertainty where an array is genuinely
ambiguous (honesty), and a defence a non-specialist could follow
(communication). Pass mark 70 of 100, with no section below 10,
and the honesty override stated in the rubric.

## Array A

- **Inspection numbers.** Shape 5 by 5; min 0, max 255,
  average 127.8.
- **Reading.** Every row is identical, and the columns climb
  evenly from black on the left to white on the right: a smooth
  gradient running left to right — light falling across a
  surface, a wall lit from a window on its right, a sky at dawn
  reduced to five columns.
- **Defence anchor.** Variation exists only across columns;
  down any column the value never changes.

## Array B

- **Inspection numbers.** Shape 5 by 5; min 0, max 255,
  average 132.6 (thirteen 255s, twelve 0s).
- **Reading.** Perfect alternation at the single-square scale,
  using only the scale's two extremes: a manufactured pattern —
  a test card, a chessboard seen at exactly one square per
  cell, woven cloth under magnification.
- **Defence anchor.** A natural photograph is implausible: real
  sensors and real light never alternate perfectly, cell by
  cell, with nothing in between.

## Array C

- **Inspection numbers.** Shape 5 by 5; min 110, max 255,
  average 115.8.
- **Reading.** Flat mid-grey everywhere except the single
  centre entry at 255: one bright point in a dim, even field —
  a distant lamp or star in a dark sky (the field reads dark
  because 110 is the local background of a night exposure in
  this telling), or a single hot, faulty sensor cell in an
  otherwise ordinary picture.
- **Defence anchor.** The numbers cannot decide between those
  two readings; a neighbouring frame can. Both readings earn
  full marks when the undecidability is stated.

## What the three arrays teach, in sequence

A smooth one-directional change is a gradient, the signature of
light falling across a surface. A table using only the scale's
two extremes, in a perfect alternation, is almost never a
photograph of the world — the world does not alternate
perfectly, square by square — it is a made pattern, a test card
or a woven grid seen very close. And a flat table with one
blazing entry is a single point of light, or a single fault,
and the numbers alone cannot tell you which — which is itself
the lesson. Some questions the table answers. Some it only
frames.
