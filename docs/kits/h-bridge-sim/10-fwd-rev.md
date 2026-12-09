# Lesson 10: Forward and Reverse

When the motor runs in **reverse**, electricity takes the other path:

1. down the **upper right** side,
2. through the motor from **right to left**,
3. down the **lower left** side to ground.

This program shows a blue dot going forward, then a green dot going in
reverse.

## What you will learn

- How to write your **own function**
- Why functions save you from writing the same code twice

## The code

```python
--8<-- "src/kits/h-bridge-sim/10-fwd-rev.py"
```

## How it works

Moving a dot along a path is the same job for both directions. Only the
path and the color are different. So instead of writing the loop twice,
we write it **once** as a function:

```python
def move_dot(path, color):
```

- `def` means "define a function".
- `move_dot` is the name we chose for it.
- `path` and `color` are its **parameters**: the information you hand
  the function each time you use it.

Then we **call** (use) the function twice, giving it different
information each time:

```python
move_dot(config.FORWARD_PATH, blue)
move_dot(config.REVERSE_PATH, green)
```

Look at `REVERSE_PATH` in `config.py`: it goes through the middle
from 27 down to 20, the opposite direction to the forward path.

## Try it

1. Add a third call that moves a red dot along the forward path.
2. Add a `speed` parameter to `move_dot`, and use it in `sleep()`.
