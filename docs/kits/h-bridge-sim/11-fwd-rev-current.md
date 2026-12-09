# Lesson 11: Flowing Current

Real current isn't one dot. It's a steady stream. Here we light every
third pixel along the path and shift the pattern one step at a time, so a
stream of dots seems to flow through the H.

## What you will learn

- How the `%` (remainder) operator makes repeating patterns
- How to make an animation by drawing many pictures, one after another

## The code

```python
--8<-- "src/kits/h-bridge-sim/11-fwd-rev-current.py"
```

## How it works

**The remainder.** `%` gives the remainder after dividing. For example,
`7 % 3` is `1`, because 7 divided by 3 is 2 with 1 left over.
Counting up, `i % 3` goes `0, 1, 2, 0, 1, 2, 0...`, so `i % 3 == 0`
is true for **every third** number.

**Drawing one picture.** `draw_current` starts with all pixels off
(`strip.fill(off)`), then lights every pixel on the path where
`(i - step) % 3 == 0`, and shows the result with one `strip.write()`.

**Making it move.** Each time `step` goes up by one, the lit pixels
are one place further along the path:

| step | lit positions along the path |
|---|---|
| 0 | 0, 3, 6, 9, ... |
| 1 | 1, 4, 7, 10, ... |
| 2 | 2, 5, 8, 11, ... |
| 3 | 0, 3, 6, 9, ... (back to the start) |

Drawing these pictures quickly, one after another, makes the dots look
like they're flowing, just like a cartoon is made of many still drawings.

## Try it

1. Use `% 4` instead of `% 3`. What changes?
2. Make the current flow faster.
3. Make the current flow backwards. (Hint: try `(i + step)`.)
