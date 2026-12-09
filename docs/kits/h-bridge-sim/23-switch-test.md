# Lesson 23: Switch Test

Before the switches can control anything, the program has to read them.
This program prints a message every time a switch opens or closes.

## What you will learn

- How to read an input pin
- What a **pull-up resistor** does
- How to notice when something **changes**

## The code

```python
--8<-- "src/kits/h-bridge-sim/23-switch-test.py"
```

## How it works

**Pull-up resistors.** Each switch connects its pin to ground (GND) when
it's closed. When it's open, the pin isn't connected to anything, and an
input that isn't connected to anything reads random values. `Pin.PULL_UP`
turns on a resistor inside the chip that gently pulls the pin up to 1.
So:

| Switch | Pin reads |
|---|---|
| open | 1 |
| closed | 0 (the switch connects it to ground) |

It can feel backwards that **closed is 0**, but it's very common in
electronics.

**Lists that line up.** `names` and `switches` are two lists in the
same order, so `names[i]` is the name of `switches[i]`. The loop
`for i in range(4):` checks all four switches.

**Only print changes.** `old_values` remembers the last value of each
switch. The program only prints when a switch's value is different from
what it was last time. Otherwise it would print thousands of messages a
second!

## Switch bounce

Flip a switch a few times and watch closely. Sometimes one flip prints
**two or more** messages, like *closed, open, closed*. That's called
**switch bounce**: the metal contacts inside bounce for a moment before
they settle. [Lesson 24](24-switch-debounce.md) fixes it.

## Try it

1. Print "ON" and "OFF" instead of "closed" and "open".
2. Count how many times each switch has been closed, and print the count.
