# Lesson 9: Follow the Forward Current

When the motor runs **forward**, electricity flows:

1. down the **upper left** side,
2. through the motor from **left to right**,
3. down the **lower right** side to ground.

`config.FORWARD_PATH` lists those pixels in that order. This program
moves a blue dot along the path, so you can watch the current's journey.

## What you will learn

- How a list can describe a path
- How the same simple loop works for any path you give it

## The code

```python
--8<-- "src/kits/h-bridge-sim/09-animate-forward.py"
```

## How it works

Here is the forward path from `config.py`:

```python
FORWARD_PATH = [10, 11, 12, 13, 14,
                20, 21, 22, 23, 24, 25, 26, 27,
                4, 3, 2, 1, 0]
```

- `10` to `14` go **down** the upper left side.
- `20` to `27` go **left to right** through the middle (the motor).
- `4` down to `0` go **down** the lower right side.

The loop is the same as in lesson 3. The only difference is that it
follows the pixels in the path's order, instead of going from 0 to 27.

## Try it

1. Make the dot blue-green by changing the color to `(0, 150, 255)`.
2. Write a path that only goes through the motor (pixels 20 to 27), and
   use it instead of `config.FORWARD_PATH`.
