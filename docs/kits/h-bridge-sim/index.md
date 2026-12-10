# H-Bridge Simulator Kit

<iframe width="560" height="315" src="https://www.youtube.com/embed/rtaaIjR2qmY?si=wnOkmseFNSZRSSjz" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

The H-Bridge Simulator lets you **see** how a robot makes a motor spin
forwards and backwards. Four switches, a strip of 28 color LEDs bent into
the shape of the letter **H**, and a real DC motor show what happens when
current flows (or doesn't) through each part of the circuit.

- Close the **upper left** and **lower right** switches: blue "current"
  flows across the H and the motor spins one way.
- Close the **upper right** and **lower left** switches: green current flows
  the other way and the motor reverses.
- Close both switches on the **same side**: that side of the H turns red.
  That's a **short circuit**!

The kit comes with a series of short MicroPython programs. Each one adds
one new idea, starting with lighting a single LED and ending with the full
simulator. All the code is in the
[`src/kits/h-bridge-sim`](https://github.com/dmccreary/robot-day/tree/main/src/kits/h-bridge-sim)
folder of this site's GitHub repository.

!!! tip "Showing the kit to students?"
    Print the one-page guide
    [How to Demo the H-Bridge Simulator](how-to-demo.html). It walks you
    through setup, a five-minute hands-on demo, and an optional short
    circuit demo, and fits on one 8.5 × 11 sheet.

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

A short circuit sends current from power straight to ground with nothing
in between to slow it down. In a real circuit that can make wires and parts
very hot, so the simulator shows it in red and keeps the motor off.

Robot motor driver chips do exactly this job, using tiny electronic
switches called transistors instead of the switches in this kit. See the
[H-Bridge activity](../../activities/h-bridge.md) for more background.

## Parts

| Part | Notes |
|---|---|
| Cytron Maker Pi RP2040 | microcontroller board with a built-in two-motor driver |
| NeoPixel (WS2812B) LED strip, 28 pixels | laid out in an H shape |
| 4 switches | each connects its pin to GND when closed |
| Small DC gear motor | plugged into the **MOTOR 2** port |
| USB cable | for power and programming |

The board runs MicroPython. The kit was tested with MicroPython 1.24.

## Wiring

Every pin number lives in one file, `config.py`. If you wire something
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

!!! note "Why MOTOR 2 and not MOTOR 1?"
    On the board this kit was built with, the MOTOR 1 forward signal (GP8)
    does not reach the motor driver, so a motor on MOTOR 1 could only spin
    one way. The motor was moved to MOTOR 2. If your board's MOTOR 1 works,
    you can use it by setting the motor pins in `config.py` to 8 and 9.

### LED layout

These are the pixel numbers in the H:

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

[Lesson 7](07-show-segments.md) lights each part in its own color so you can
check that this matches your strip.

## The configuration file

`config.py` describes the kit's hardware. Every program starts with
`import config` and then uses names like `config.NEOPIXEL_PIN` instead of
typing pin numbers.

```python
--8<-- "src/kits/h-bridge-sim/config.py"
```

## Getting started

### With Thonny (easiest)

1. Plug the board into your computer with the USB cable.
2. Open [Thonny](https://thonny.org) and choose the **MicroPython (Raspberry
   Pi Pico)** interpreter in the bottom-right corner.
3. Copy `config.py` to the board: open it, then choose **File → Save as… →
   Raspberry Pi Pico**. Every program needs it.
4. Open a lesson and press the green **Run** button.
5. Press the red **Stop** button to end it.

### With the upload script

From the kit folder, with
[mpremote](https://docs.micropython.org/en/latest/reference/mpremote.html)
installed (`pip install mpremote`):

```bash
./upload-code.sh                    # copy every .py file to the board
./upload-code.sh 30-full-demo.py    # copy just one file
```

The script finds the board by itself. Only one program can talk to the
board at a time, so disconnect Thonny first (**Run → Disconnect**), or the
script will tell you the port is busy.

## The lessons

Do the lessons in order. Each one adds one new idea.

| Lesson | What it does | New idea |
|---|---|---|
| [3. Move a Pixel](03-move-pixel.md) | A red dot runs along the strip | NeoPixels, colors, `for` loops |
| [5. Rainbow](05-rainbow-cycle.md) | A spinning rainbow | functions that return a value, `if / elif / else` |
| [7. Show the Parts of the H](07-show-segments.md) | Colors the six parts of the H | lists, and lists inside a list |
| [8. Walk Through the Parts](08-animate-segments.md) | A dot walks through each part in turn | loops inside loops |
| [9. Follow the Forward Current](09-animate-forward.md) | A blue dot follows the **forward** current path | a path made of a list of pixels |
| [10. Forward and Reverse](10-fwd-rev.md) | Forward in blue, then **reverse** in green | writing your own function |
| [11. Flowing Current](11-fwd-rev-current.md) | A stream of dots flows along each path | the `%` (remainder) trick for animation |
| [20. Motor Test](20-motor-test.md) | Motor: forward, stop, reverse, stop… | PWM motor control, `try / finally` |
| [21. Stop the Motor](21-stop-motors.md) | Turns the motor off | a safety program |
| [23. Switch Test](23-switch-test.md) | Prints when each switch opens or closes | reading inputs, pull-up resistors |
| [24. Switch Debounce](24-switch-debounce.md) | The same, without the extra "bounce" messages | debouncing |
| [25. Switches Control the LEDs](25-switch-leds.md) | The switches draw the current on the LEDs | deciding what's happening from several inputs |
| [30. Full Demo](30-full-demo.md) | Switches control the LEDs **and** the motor | putting it all together |

The board also has a `main.py` file. The board runs `main.py` by itself
every time it powers on, and this kit's `main.py` starts the
[full demo](30-full-demo.md). That way the simulator works as soon as you
plug it in, with no computer needed.

## Settings you can change

All of these are in `config.py`:

| Setting | What it does |
|---|---|
| `POWER_LEVEL` | Motor speed, from 0 to 65535. The kit uses 30000. Small motors may not start below about 20000. |
| `MOTOR_PWM_FREQUENCY` | How many times a second the motor power is switched on and off (50). |
| `FORWARD_PATH`, `REVERSE_PATH` | The pixels the current flows through, in order. |
| `..._PIXELS` lists | Which pixels make up each part of the H. |
| pin numbers | Where everything is plugged in. |

## Troubleshooting

| Problem | Fix |
|---|---|
| `ImportError: no module named 'config'` | Copy `config.py` to the board. |
| The upload script says it can't open the port | Thonny (or another program) is connected. Use **Run → Disconnect** in Thonny. |
| The motor keeps running after a program stops | Run [lesson 21](21-stop-motors.md), or unplug the USB cable. |
| The motor only spins one way | Press the **M2A** and **M2B** buttons on the board. If both directions work there, check `MOTOR_FORWARD_PIN` and `MOTOR_REVERSE_PIN` in `config.py`. If one button doesn't work, that side of the motor driver or its connector is faulty, so try the other motor port. |
| The motor hums but doesn't turn | Raise `POWER_LEVEL` in `config.py`. |
| The wrong part of the H lights up | Run [lesson 7](07-show-segments.md) and fix the pixel lists and paths in `config.py`. |
| One flip of a switch prints two messages | That's switch bounce. [Lesson 24](24-switch-debounce.md) shows how to fix it. |
| The board stops answering | Unplug the USB cable and plug it back in. |
