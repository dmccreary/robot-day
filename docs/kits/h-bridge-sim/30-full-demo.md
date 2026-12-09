# Lesson 30: Full Demo

This is the complete H-Bridge Simulator: the switches control the LEDs
**and** the real motor.

| Switches closed | LEDs | Motor |
|---|---|---|
| upper left + lower right | blue current flows forward | **forward** |
| upper right + lower left | green current flows in reverse | **reverse** |
| both switches on one side | that side turns red | off |
| all four | both sides red | off |
| anything else | off | off |

This is also the program the board runs by itself when it powers on
(see [`main.py`](#mainpy-starting-the-demo-at-power-on) below).

## What you will learn

- How to combine everything from the earlier lessons into one program
- How to do something only **once** when a state changes, and something
  else **every** time around the loop

## The code

```python
--8<-- "src/kits/h-bridge-sim/30-full-demo.py"
```

## How it works

This program is [lesson 25](25-switch-leds.md) plus the motor code from
[lesson 20](20-motor-test.md). Each time around the loop it:

1. **Decides what's happening** with `what_is_happening()`.
2. **If the state changed,** prints it and sets the motor: forward,
   reverse, or stopped. Setting the motor only when the state changes
   means it isn't switched over and over while nothing is happening.
3. **Draws the LEDs,** every time around the loop, so the current keeps
   flowing.

**The motor is never on during a short circuit.** Only `"forward"` and
`"reverse"` start the motor. Every other state, including all the short
circuits, stops it.

**`finally` keeps it safe.** When the program ends for any reason, the
`finally:` part stops the motor and turns off the LEDs.

## main.py: starting the demo at power-on

When the board powers on, it looks for a file called `main.py` and runs
it. This kit's `main.py` is just one line that runs the full demo:

```python
--8<-- "src/kits/h-bridge-sim/main.py"
```

Both `main.py` and `30-full-demo.py` must be on the board (and
`config.py` too). Then the simulator works as soon as you plug it in,
even into a USB power bank, with no computer needed.

!!! note
    When Thonny connects to the board, it stops `main.py`, and the
    program turns the motor off as it ends. That's expected. Unplug the
    board and plug it back in to start the demo again.

## Try it

1. Make the motor start slowly and speed up when it changes direction.
2. Beep the board's buzzer (GP22) when there's a short circuit.
3. Add a "brake" state: when **both lower** switches are closed, turn both
   motor inputs fully on. (Look up "motor brake" for H-bridge drivers!)
