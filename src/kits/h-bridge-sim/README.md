# H-Bridge Simulator Kit

Learn how a robot makes a motor spin **forwards and backwards** by building
an H-bridge you can see. Four switches, a strip of 28 color LEDs bent into
the shape of the letter **H**, and a real DC motor show what happens when
current flows (or doesn't) through each part of the circuit.

Close the right two switches and blue "current" flows across the H and the
motor spins one way. Close the other two and green current flows the other
way and the motor reverses. Close two switches on the same side and the H
turns red: that's a **short circuit**.

## What is an H-bridge?

A DC motor spins one way when current goes through it from left to right,
and the other way when current goes from right to left. An H-bridge is four
switches arranged around the motor like the letter H:

```
        + power
     ┌─────┴─────┐
  UPPER        UPPER
  LEFT         RIGHT
     │           │
     ├──(MOTOR)──┤
     │           │
  LOWER        LOWER
  LEFT         RIGHT
     └─────┬─────┘
        ground
```

| Switches closed | Current path | Motor |
|---|---|---|
| upper left + lower right | down the left, **left → right** through the motor, down the right | **forward** |
| upper right + lower left | down the right, **right → left** through the motor, down the left | **reverse** |
| upper left + lower left (or both right) | straight from power to ground, skipping the motor | **short circuit!** |
| any other combination | no complete path | off |

Robot motor drivers do exactly this with tiny electronic switches
(transistors) instead of the switches in this kit. The board's motor driver
chip is an H-bridge too.

## Parts

| Part | Notes |
|---|---|
| Cytron Maker Pi RP2040 | RP2040 microcontroller board with a built-in two-motor driver |
| NeoPixel (WS2812B) LED strip, 28 pixels | laid out in an H shape |
| 4 switches | each connects its pin to GND when closed |
| Small DC gear motor | plugged into the **MOTOR 2** port |
| USB cable | for power and programming |

The board runs MicroPython (version 1.24 was used to test this kit).

## Wiring

All pin numbers live in [`config.py`](config.py). If you wire something
differently, change it there and every program follows.

| What | Pin | `config.py` name |
|---|---|---|
| NeoPixel strip data | GP12 | `NEOPIXEL_PIN` |
| Upper left switch | GP2 | `UPPER_LEFT_SWITCH_PIN` |
| Lower left switch | GP3 | `LOWER_LEFT_SWITCH_PIN` |
| Upper right switch | GP14 | `UPPER_RIGHT_SWITCH_PIN` |
| Lower right switch | GP13 | `LOWER_RIGHT_SWITCH_PIN` |
| Motor forward (M2A) | GP10 | `MOTOR_FORWARD_PIN` |
| Motor reverse (M2B) | GP11 | `MOTOR_REVERSE_PIN` |

The other side of each switch goes to **GND**. The programs turn on each
pin's internal pull-up resistor, so a pin reads **1 when its switch is
open** and **0 when it is closed**.

> **Why MOTOR 2 and not MOTOR 1?** On the board this kit was built with, the
> MOTOR 1 forward signal (GP8) does not reach the motor driver, so a motor on
> MOTOR 1 could only spin one way. The motor was moved to MOTOR 2. If your
> board's MOTOR 1 works, you can use it by setting the motor pins in
> `config.py` to 8 and 9.

### LED layout

The pixel numbers in the H, as listed in `config.py`:

```
   UPPER LEFT          UPPER RIGHT
   10 (top)             9 (top)
   11                   8
   12                   7
   13                   6
   14                   5
     20 21 22 23 24 25 26 27     <- MIDDLE (the motor)
   15                   4
   16                   3
   17                   2
   18                   1
   19 (bottom)          0 (bottom)
   LOWER LEFT          LOWER RIGHT
```

Run lesson 7 to light each part in its own color and check that this
matches your strip.

## Getting started

### With Thonny (easiest)

1. Plug the board into your computer with the USB cable.
2. Open [Thonny](https://thonny.org) and choose the MicroPython (Raspberry Pi
   Pico) interpreter in the bottom-right corner.
3. Copy `config.py` to the board: open it, then **File → Save as… →
   Raspberry Pi Pico**. Every program needs it.
4. Open any lesson and press the green **Run** button.
5. Press the red **Stop** button to end it.

### With the upload script

From this folder, with [mpremote](https://docs.micropython.org/en/latest/reference/mpremote.html)
installed (`pip install mpremote`):

```bash
./upload-code.sh                    # copy every .py file to the board
./upload-code.sh 30-full-demo.py    # copy just one file
```

The script finds the board by itself. Only one program can talk to the
board at a time, so disconnect Thonny first (**Run → Disconnect**) or the
script will tell you the port is busy.

## The lessons

Each lesson adds one new idea. Do them in order.

| File | What it does | New idea |
|---|---|---|
| [`03-move-pixel.py`](03-move-pixel.py) | A red dot runs along the strip | NeoPixels, colors as (red, green, blue), `for` loops |
| [`05-rainbow-cycle.py`](05-rainbow-cycle.py) | A spinning rainbow | functions that return a value, `if / elif / else` |
| [`07-show-segments.py`](07-show-segments.py) | Colors the six parts of the H | lists, and lists inside a list |
| [`08-animate-segments.py`](08-animate-segments.py) | A dot walks through each part in turn | loops inside loops |
| [`09-animate-forward.py`](09-animate-forward.py) | A blue dot follows the **forward** current path | following a path made of a list of pixels |
| [`10-fwd-rev.py`](10-fwd-rev.py) | Forward in blue, then **reverse** in green | writing your own function and using it twice |
| [`11-fwd-rev-current.py`](11-fwd-rev-current.py) | A stream of dots flows along each path | the `%` (remainder) trick for animation |
| [`20-motor-test.py`](20-motor-test.py) | Motor: forward, stop, reverse, stop… | PWM motor control, `try / finally` |
| [`21-stop-motors.py`](21-stop-motors.py) | Turns the motor off | (run this if the motor is ever stuck on) |
| [`23-switch-test.py`](23-switch-test.py) | Prints when each switch opens or closes | reading inputs, pull-up resistors |
| [`24-switch-debounce.py`](24-switch-debounce.py) | Same, without the extra "bounce" messages | debouncing |
| [`25-switch-leds.py`](25-switch-leds.py) | The switches control the LEDs | deciding what's happening from several inputs |
| [`30-full-demo.py`](30-full-demo.py) | Switches control the LEDs **and** the motor | putting it all together |
| [`main.py`](main.py) | Runs the full demo when the board powers on | |

## How the full demo works

[`30-full-demo.py`](30-full-demo.py) repeats these steps over and over,
several times a second:

1. **Read the switches.** `what_is_happening()` checks all four switches and
   returns one of: `"forward"`, `"reverse"`, `"short circuit on the left"`,
   `"short circuit on the right"`, `"short circuit on both sides"` or
   `"off"`. Short circuits are checked first, because they matter most.
2. **If the answer changed,** print it and set the motor: forward, reverse,
   or stopped. The motor driver always turns one side off before turning the
   other side on.
3. **Draw the LEDs:** blue flowing dots for forward, green for reverse, red
   for a short circuit, dark for off.

If the program stops for any reason (like pressing Stop), the `finally:`
part turns off the motor and the LEDs, so the motor never keeps running by
itself.

`main.py` is the program the board runs by itself whenever it powers on. It
just runs `30-full-demo.py`, so both files must be on the board.

## Settings you can change

All in [`config.py`](config.py):

| Setting | What it does |
|---|---|
| `POWER_LEVEL` | Motor speed, from 0 to 65535. The kit uses 30000. Small motors may not start below about 20000. |
| `MOTOR_PWM_FREQUENCY` | How many times a second the motor power is switched on and off (50). |
| `FORWARD_PATH`, `REVERSE_PATH` | The pixels the current flows through, in order. Change these if your strip is laid out differently. |
| `*_PIXELS` | Which pixels make up each part of the H. |
| pin numbers | Where everything is plugged in. |

## Troubleshooting

| Problem | Fix |
|---|---|
| `ImportError: no module named 'config'` | Copy `config.py` to the board. |
| The upload script says it can't open the port | Thonny (or another program) is connected. Use **Run → Disconnect** in Thonny. |
| The motor keeps running after a program stops | Run `21-stop-motors.py`, or unplug the USB cable. |
| The motor only spins one way | Press the **M2A** and **M2B** buttons on the board. If both directions work there, check `MOTOR_FORWARD_PIN` / `MOTOR_REVERSE_PIN` in `config.py`. If one button doesn't work, that side of the motor driver or its connector is faulty — try the other motor port. |
| The motor hums but doesn't turn | Raise `POWER_LEVEL` in `config.py`. |
| The wrong part of the H lights up | Run lesson 7 and fix the `*_PIXELS` lists and paths in `config.py`. |
| One flip of a switch prints two messages | That's switch bounce. Lesson 24 shows how to fix it. |
| The board stops answering | Unplug the USB cable and plug it back in. |

## Ideas to try

- Make the current flow faster or slower (change `sleep(0.15)`).
- Use different colors for forward and reverse.
- Flash the red short-circuit warning on and off.
- Play a warning beep on a short circuit with the board's buzzer (GP22).
- Slowly speed the motor up instead of starting it at full speed.
