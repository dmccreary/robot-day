# Lesson 20: Motor Test

Time for the real motor! This program makes it go forward for 2 seconds,
stop for 1 second, go in reverse for 2 seconds, and stop for 3 seconds,
over and over.

## What you will learn

- How the board's motor driver makes a motor go forward or reverse
- How **PWM** controls how much power the motor gets
- How `try` and `finally` make sure the motor always stops

## The code

```python
--8<-- "src/kits/h-bridge-sim/20-motor-test.py"
```

## How it works

**The motor driver.** The Maker Pi RP2040 has a motor driver chip built
in. It is an H-bridge, just like the one the kit simulates! It has two
inputs for each motor:

| Forward input (GP10) | Reverse input (GP11) | Motor |
|---|---|---|
| on | off | forward |
| off | on | reverse |
| off | off | stopped |

**PWM: pulse width modulation.** A pin can only be fully on or fully off.
To give the motor *some* power, PWM switches the pin on and off very
quickly. The duty number, from 0 to 65535, says how much of the time the
pin is on:

| duty | on for | motor |
|---|---|---|
| 0 | never | stopped |
| 30000 | about 46% of the time | medium speed |
| 65535 | all the time | full speed |

`config.POWER_LEVEL` sets the duty the kit uses (30000).
`config.MOTOR_PWM_FREQUENCY` (50) means the pin goes on and off 50 times
a second. See the [Pulse Width activity](../../activities/pwm.md) to learn
more.

**One side at a time.** `forward()` and `reverse()` both call `stop()`
first, so the two inputs are never on at the same time.

**`try` and `finally`.** Everything inside `try:` runs as normal. When
the program ends for *any* reason, like pressing **Stop**, the code inside
`finally:` runs. That's where the program stops the motor. Without it,
the motor could keep spinning after the program has ended.

!!! warning
    Keep fingers and hair away from the motor and wheel while it runs.

## Try it

1. Change `POWER_LEVEL` in `config.py` to make the motor faster or
   slower. What is the smallest number that still makes it turn?
2. Make the motor go forward longer than it goes in reverse.
