# Lesson 5: Rainbow

Fill the whole strip with a rainbow and make it slowly spin around.

## What you will learn

- How to write a **function** that gives back (returns) a value
- How `if`, `elif` and `else` choose between different choices
- How to mix colors by fading one color out while another fades in

## The code

```python
--8<-- "src/kits/h-bridge-sim/05-rainbow-cycle.py"
```

## How it works

**The `wheel` function.** Think of the colors of the rainbow arranged
around a circle, like a color wheel. `wheel(position)` takes a number from
0 to 255 that says where you are around the circle, and returns the color
at that spot:

| position | color |
|---|---|
| 0 | red |
| 85 | green |
| 170 | blue |
| 255 | almost back to red |

Between those points, one color fades out while the next fades in. For
example, at position 42 the color is `(129, 126, 0)`: half red and half
green, which looks yellow.

**Spreading the rainbow.** `i * 256 // config.NUMBER_PIXELS` gives each
pixel its own spot on the color wheel, so the whole rainbow fits along the
strip. (`//` divides and throws away the remainder, giving a whole number.)

**Making it spin.** `shift` is added to every pixel's position. Each time
around the loop, `shift` goes up by one, so every color moves one step
around the wheel. The `% 256` keeps the number between 0 and 255: when
it reaches 256 it wraps back around to 0.

## Try it

1. Make the rainbow spin faster or slower by changing `sleep(0.02)`.
2. Change `shift + 1` to `shift + 5`. What changes?
3. Make the rainbow spin the other way.
