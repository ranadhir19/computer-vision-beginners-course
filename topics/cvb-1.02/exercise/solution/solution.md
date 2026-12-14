# CVB 1.02 Tutorial Exercise — Reference Solution

**REFERENCE SOLUTION — read this only after you have written your
own four two-sentence justifications for the exercise in
`../exercise.md`.**

Topic: CVB 1.02 Colour and channels · Part 4 — Tutorial
Course repository: https://github.com/ranadhir19/computer-vision-beginners-course

Notice the shape the four answers share: no task chose "colour,
because the picture has colour", and no task chose greyscale
because it is simpler. Each chose the representation in which the
task's own distinction is *largest and most stable*. The picture
never decides. The task decides, and the channels merely report
what each choice would cost.

- **Task 1 — hue (or RGB argued as hue).** Ripeness *is* a colour
  distinction: ripe and unripe fruit share shape and near-share
  brightness (in the patch, the tomato's weighted grey of 87 sits
  *below* the leaf's 112 — brightness points the wrong way), while
  their hues sit about 120 degrees apart (red at about 4 degrees,
  green at about 125). Breaking condition: fruit photographed under
  a strongly tinted light, which drags every hue with it.
- **Task 2 — weighted greyscale.** The lettering distinction is a
  brightness distinction — paint darker than wood — that survives
  every tint, while colour hands the reader a quarrel of wood and
  paint tints that varies from sign to sign and hour to hour.
  Breaking condition: a paint and a wood whose brightnesses
  coincide (the collision from the Whiteboard: a brick red of
  (180, 0, 0) and a leaf green of (0, 92, 0) share a weighted
  greyscale of 53.8 and 54.0) — stated, the answer still earns full
  marks; the fix (a named channel where they separate) earns the
  discussion point.
- **Task 3 — weighted greyscale.** Shells and sand differ in
  brightness under both skies; the sand's tint — a colour
  property — is the thing that changes with the weather, so colour
  keeps exactly the evidence that will not sit still. Breaking
  condition: wet patches as pale as the shells, which is a
  brightness collision and must be named as the counter's known
  failure.
- **Task 4 — hue, with value as the night check.** At noon the lamp
  is found by its hue, the one property its brightness cannot
  supply among many bright objects; at midnight its hue still
  holds while its value tops the scene, so hue with a brightness
  floor works at both hours, where a brightness-only rule fails at
  noon and a brightness-rank rule fails by construction. Breaking
  condition: other red objects in the noon scene — the answer must
  concede that hue alone then needs the lamp's known position or
  shape beside it.

## How the marking works

Grading follows the rubric published with the exercise (in
`../exercise.md`): the distinction correctly identified
(conceptual understanding), the representation's effect on that
distinction correctly stated (implementation, here reasoned rather
than coded), the breaking condition named for each choice
(honesty), and each justification complete in its two sentences
(communication). 100 points, pass mark 70, no section below 10,
and the honesty override: a choice defended with no breaking
condition, or a claim that a representation loses nothing, fails
the honesty section outright, and with it the exercise, whatever
the total.
