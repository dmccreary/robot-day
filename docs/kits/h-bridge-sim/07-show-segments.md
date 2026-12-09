# Lesson 7: Show the Parts of the H

The LED strip is bent into the shape of the letter H. This program paints
each of the six parts of the H a different color, so you can see which
pixels belong to which part. It runs once and then stops.

## What you will learn

- How to keep a **list** of things
- How a list can hold other lists
- How to take a list of items apart in a `for` loop

## The code

```python
--8<-- "src/kits/h-bridge-sim/07-show-segments.py"
```

## What you will see

| Part of the H | Color |
|---|---|
| lower right | red |
| upper right | orange |
| upper left | yellow |
| lower left | green |
| middle left | blue |
| middle right | purple |

The program also prints each part's pixel numbers in Thonny's Shell.

!!! tip "Check your strip"
    If the colors appear in the wrong places, your strip is laid out
    differently from this kit's. Fix the `..._PIXELS` lists and the
    `FORWARD_PATH` and `REVERSE_PATH` lists in `config.py` to match.

## How it works

**The pixel lists.** `config.py` has a list of pixel numbers for each part
of the H, such as `UPPER_LEFT_PIXELS = [10, 11, 12, 13, 14]`.

**A list of parts.** `parts` is a list, and each item in it is a group of
four things in parentheses: the part's name, its pixel list, its color,
and the color's name. A group like this, in parentheses, is called a
**tuple**.

**Taking each part apart.** In `for name, pixels, color, color_name in parts:`
Python takes the four things in each group and puts them in four
variables, one part at a time.

**One `write()` at the end.** The inner loop sets every pixel of the part,
but the strip doesn't change until `strip.write()` at the very end. Then
all six parts light up at once.

## Try it

1. Change the colors of the parts.
2. Make only the middle (the motor) light up.
