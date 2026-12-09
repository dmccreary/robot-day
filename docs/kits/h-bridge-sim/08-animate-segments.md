# Lesson 8: Walk Through the Parts

A dot walks through the pixels of one part of the H, then the next part,
and so on, using a different color for each part.

## What you will learn

- How to put a loop inside another loop
- How the order of the pixels in a list sets the direction a dot moves

## The code

```python
--8<-- "src/kits/h-bridge-sim/08-animate-segments.py"
```

## How it works

There are **three loops**, one inside another:

1. `while True:` repeats the whole show forever.
2. `for name, pixels, color in parts:` goes through the six parts, one at
   a time.
3. `for p in pixels:` goes through the pixels of one part, one at a time.

The innermost loop does the work: light pixel `p`, show it, wait, then
turn it off before moving on.

Watch the direction the dot moves in each part. It always follows the
order of the numbers in the list. For example, the lower right list is
`[0, 1, 2, 3, 4]` and pixel 0 is at the bottom, so the dot moves **up**
the lower right side.

## Try it

1. Make the dot walk through the parts in a different order by moving the
   lines in the `parts` list.
2. Leave each pixel on instead of turning it off. (Hint: which line do
   you remove?)
