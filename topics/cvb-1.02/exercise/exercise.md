# CVB 1.02 Tutorial Exercise — Choose the Representation

Topic: CVB 1.02 Colour and channels · Part 4 — Tutorial
Course repository: https://github.com/ranadhir19/computer-vision-beginners-course

## The method

This topic's skill was never the splitting — splitting is three
lines. The skill is the choosing. For every task, answer three
questions in order:

1. What distinction does the task live on — is the difference
   between success and failure a colour difference, a brightness
   difference, or a shape that either could carry?
2. What does each candidate representation do to that distinction —
   keep it, merge it, or drown it in differences the task does not
   care about?
3. What changes in the world could break your choice — light
   changing, tint changing, the same object in a different colour?

Skip the third question and the choice is a fair-weather choice,
and this course marks it as one.

## The exercise

For each task: (a) name the representation you would hand onward —
full RGB, a single named channel, weighted greyscale, or hue (with
saturation and value available); (b) justify the choice in exactly
two sentences, the first naming the distinction the task lives on,
the second naming the condition that would break your choice.

Written answers only — the code for every representation already
exists from the Coding Session, and none of it is the hard part.
Allow about twenty minutes.

1. **The sorting line.** Photographs of a conveyor carrying ripe
   tomatoes, unripe (green) tomatoes, and leaves. The sorter must
   keep the ripe fruit and reject everything else.
2. **The sign reader.** Painted wooden signs photographed outdoors
   at all hours, in sun and in lamplight, the paint always darker
   than the wood but the woods and paints of many colours. The
   reader must find the lettering.
3. **The shell counter.** Pale shells on dark wet sand, photographed
   on bright and overcast days. The counter must count the shells;
   the sand's tint varies with the weather, its darkness does not.
4. **The warning lamp.** A red harbour lamp that must be detected
   in harbour photographs taken at noon and at midnight; at
   midnight it is the brightest thing in the scene, at noon one
   red object among many.

When you have written all four justifications, read the reference
solution in `solution/solution.md` and mark your work against the
rubric below.

## Grading rubric (100 points)

100 points, four quarters of 25, pass mark 70, an honesty override,
and redo routing per section. The exercise is four tasks; each task
is marked inside the same four sections.

| Section | Pts | What earns them |
|---|---|---|
| A. Conceptual understanding | 25 | The distinction each task lives on correctly identified: ripeness as a colour distinction (7); lettering as a brightness distinction (6); shells against sand as a brightness distinction stable across skies (6); the lamp as a hue distinction at two very different brightnesses (6) |
| B. Correct implementation (reasoned) | 25 | The chosen representation's effect on that distinction correctly stated for each task — what it keeps, merges or drowns — 6 points per task, 7 for the task whose reasoning uses the patch numbers from the Whiteboard (the tomato's weighted grey of 87 sitting below the leaf's 112) |
| C. Evaluation honesty | 25 | A breaking condition named for each choice (6 per task, 7 for the lamp task, whose answer must concede that other red objects at noon defeat hue alone); a defensible second answer, where the reference solution allows one, is credited in full when its condition is stated |
| D. Communication | 25 | Each justification complete in exactly two sentences (13, roughly 3 per task); each first sentence names the distinction and each second names the breaking condition, in language a non-specialist could act on (12) |

- **Pass mark: 70 of 100**, with no section below 10.
- **Honesty override:** a choice defended with no breaking
  condition, or a claim that a representation loses nothing, fails
  section C outright, and with it the exercise, whatever the total.
- **Redo routing:** a failing section is redone alone, not the
  whole exercise — section A redo: re-identify the distinction for
  the tasks that were misread, using the three method questions
  aloud; section B redo: restate the chosen representation's effect
  for the failing tasks from the patch numbers; section C redo: add
  the missing breaking condition for each choice that lacks one;
  section D redo: rewrite the justifications that overran two
  sentences or buried the distinction. One redo per section is
  included; the re-mark is on the redone section only.

## An honesty note

Two of these tasks have a defensible second answer, and the marking
says so in the open: the shell counter can be defended in a single
channel if the argument is made from the sand's own channels, and
the sign reader can be defended in colour for one special case —
fresh paint of a known colour — if the light condition is stated.
A choice defended with its breaking condition named is worth more
in this course than the reference choice stated bare.
