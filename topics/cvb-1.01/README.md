# CVB 1.01 — What a Computer Sees: Images as Arrays

Course: Computer Vision for Beginners — The Complete Course
Module 1: Seeing like a machine
Topic: CVB 1.01 What a computer sees — images as arrays

Course repository: https://github.com/ranadhir19/computer-vision-beginners-course

This folder holds the companion material for topic CVB 1.01. The
shared worked example for all four parts is a fictional composite:
a small harbour before sunrise, with one lamp still lit above dark
water. The lamp is reduced to a 5 by 5 greyscale grid that can be
checked with a pencil:

```text
 20  20  20  20  20
 20 180 180 180  20
 20 180 240 180  20
 20 180 180 180  20
 20  20  20  20  20
```

The dark surround is 20, the lamp's lit face is 180, and its hot
centre is 240, on the scale where 0 is black and 255 is white.
The grid sums to 2,000, so its mean is exactly 80. Its minimum
is 20 and its maximum is 240.

## The four parts

1. **Part 1 — Learning Session: What a Computer Sees — Images as Arrays.**
   A harbour photograph is taken apart until only numbers are
   left, then the numbers are explained: rows, columns, one
   brightness table or three colour tables, and every value
   between 0 and 255. No code in this part.
2. **Part 2 — Whiteboard: Brightness and Contrast Are Arithmetic.**
   The same lamp as 25 numbers, worked by hand. Brightness is
   adding the same number to every entry, with clipping at the
   top of the scale. Contrast is stretching every entry away
   from the table's own average of 80, with clipping at both ends.
3. **Part 3 — Coding Session: Images in Python — Load, Inspect, Slice.**
   The whiteboard lamp is rebuilt in NumPy and Pillow and made
   to prove it agrees with the pencil. The runnable listing is
   in `code/cvb_1_01.py`. It covers shape, storage type, range
   and average, a save and reload round trip checked entry for
   entry, slicing as cropping, and the storage trap in which
   adding 30 to the brightest pixel in unsigned 8-bit storage
   returns 14 instead of clipping to 255.
4. **Part 4 — Tutorial: Three Mystery Arrays.**
   The course run backwards: three tables of numbers with no
   pictures. Reconstruct each picture, defend the reconstruction
   entry by entry, and say honestly where the numbers cannot
   decide. The exercise is in `exercise/exercise.md`; its
   reference solution is in `exercise/solution/solution.md`,
   in a clearly marked solution folder so the exercise can be
   attempted first.

## Contents of this folder

- `code/cvb_1_01.py` — the Coding Session listing, runnable as shown.
- `code/requirements.txt` — a note naming the free, ordinary tools used.
- `exercise/exercise.md` — the printable mystery-array exercise,
  including its 100-point numeric rubric.
- `exercise/solution/solution.md` — the reference solution.
- `validate.py` — checks that this companion material is complete
  and that the code listing runs and matches the worked example.

## Prerequisites

- Basic Python: variables, lists, printing, and running a script.
- NumPy arrays at Machine Learning for Beginners level: building
  an array, reading its shape, and doing arithmetic on a whole
  array at once.

No earlier Computer Vision for Beginners topic is required; this
is the first topic of Module 1.

## Cross-reference

The weighted-average refresher in this course is at intuition
level: an average is a sum shared out evenly, and a weighted
average gives some entries more say than others before the
sharing out. Learners who want the machinery underneath that
intuition — the formal definitions, notation and derivations —
will find it in Mathematics for Data Scientists, Module 1.
That material is an optional deepening, not a requirement for
this topic.
