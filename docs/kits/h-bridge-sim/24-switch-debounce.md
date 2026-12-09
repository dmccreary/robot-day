# Lesson 24: Switch Debounce

When a metal switch closes, its contacts bounce against each other for a
few thousandths of a second, so the pin flickers `0, 1, 0, 1, 0` before
it settles. The program is so fast that it sees each flicker as a new
flip. This lesson fixes that.

## What you will learn

- What **debouncing** is
- A simple way to debounce: check twice

## The code

```python
--8<-- "src/kits/h-bridge-sim/24-switch-debounce.py"
```

## How it works

This is the same as [lesson 23](23-switch-test.md), with one change. When
a switch seems to change, the program:

1. waits 20 thousandths of a second (`sleep(0.02)`), which is longer
   than the bounce lasts,
2. reads the switch again,
3. only believes the change if the switch **still** has the new value.

A bounce is over by the time the program checks again, so it's ignored.
A real flip is still there, so it's printed.

## Try it

1. Change the wait to `sleep(0.001)`. Do bounces sneak through again?
2. Change it to `sleep(0.5)` and flip a switch quickly on and off.
   What goes wrong when the wait is too long?
