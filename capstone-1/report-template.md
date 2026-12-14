# Capstone 1 Visual Report — See It, Filter It

Your name or handle:
Date:

Copy this skeleton, fill in every section, and keep every output
picture beside the arithmetic that produced it. A picture with no
arithmetic next to it earns no marks for that picture.

## 1. Inspection

- Well: shape, dtype, minimum, maximum, sum, mean.
- Flags: shape, dtype, minimum, maximum.
- Lamp strip: the two pixels, as loaded.
- Round trip: state the file you saved, the file you reloaded, and
  whether the reloaded array came back identical — and how you
  checked (asserted in code, or compared another way).

## 2. Representation choices

For each image, two sentences each: which representation your
later stages use, what that representation keeps, and what each
rejected representation would have destroyed.

- Well:
- Flags:
- Lamp strip:

## 3. The well, blurred

- Your valid-region blur table (4 by 4, one decimal place):
- In one or two sentences: what did the blur do to the single pale
  stone (the 90), and why?

## 4. The well, edges

- Your Sobel-x valid-region table (4 by 4):
- Edge cells above a threshold of 100: (count, of 16)
- Edge cells at or above a threshold of 300: (count, of 16)
- Price of the 300 threshold, in one sentence — what you keep and
  what you lose:
- Price of the 100 threshold, in one sentence — what you keep and
  what you accept:

## 5. The flags — every boundary

List every boundary between flags. For each one, state the
representation it was found in.

- Boundary 1 — between: / found in:
- Boundary 2 — between: / found in:
- Boundary 3 — between: / found in:
- Boundary 4 — between: / found in:
- If any boundary did not appear in the first representation you
  tried, say so here, and name the representation that showed it:

## 6. The lamp strip

- Hue, saturation and value of the first pixel:
- Hue, saturation and value of the second pixel:
- Your one sentence about the lamp's colour, written for a harbour
  master who has never seen a hue table:

## 7. Limits

One closing paragraph: what this pipeline, on this evidence,
cannot see. Name at least two limits your own pipeline actually
exhibited, tied to your own tables above — a limit you fell into
and then named is worth more than a clean report that names none.

## 8. Self-score

Score each section against the rubric in the capstone README
before you submit:

- A. Conceptual understanding: / 25
- B. Correct implementation: / 25
- C. Evaluation honesty: / 25
- D. Communication: / 25
- Total: / 100 (70 to pass, no section below 10)
