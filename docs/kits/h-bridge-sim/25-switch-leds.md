# Lesson 25: Switches Control the LEDs

Now the switches control the H! Close switches to make a path for the
current, and the LEDs show what happens:

| Switches closed | What you see |
|---|---|
| upper left + lower right | **forward**: blue current flows |
| upper right + lower left | **reverse**: green current flows |
| both switches on one side | **short circuit**: that side turns red |
| all four | short circuit on both sides: both sides red |
| anything else | no path for the current: LEDs off |

The motor isn't used yet. It's added in [lesson 30](30-full-demo.md).

## What you will learn

- How to make a decision from several inputs at once
- How to use `and` to check two things together
- Why the order of `if` and `elif` tests matters

## The code

```python
--8<-- "src/kits/h-bridge-sim/25-switch-leds.py"
```

## How it works

The program repeats three steps, several times a second.

**1. Decide what's happening.** `what_is_happening()` reads all four
switches and returns a short description, like `"forward"`.
`ul and lr` is true only when **both** the upper left **and** the lower
right switches are closed.

The short circuits are checked **first**. Imagine the upper left, lower
left and lower right switches are all closed. The upper left and lower
right would make a forward path, but the upper left and lower left also
make a short circuit. The short circuit is more important, so it must be
caught first. Python stops at the first test that's true, so the order
of the tests decides which answer wins.

**2. Print only changes.** `last_state` remembers the answer from last
time, so the message is only printed when something changes.

**3. Draw the picture.** Start with every pixel off, light the right
pixels for the current state, then show it with one `strip.write()`.
`step` goes up every time around the loop, which makes the current flow,
just like in [lesson 11](11-fwd-rev-current.md).

## Try it

1. Make the short circuit flash on and off. (Hint: use `step % 2`.)
2. Show a dim white H when the state is `"off"`.
