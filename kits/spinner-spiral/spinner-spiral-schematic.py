#!/usr/bin/env python3
"""Render the high-level schematic for the Spinner Spiral lab.

Prompt:
    Draw a high-level schematic of the Spinner Spiral lab, flowing left to
    right. On the left, BT1 is a USB battery pack (5 V USB output), drawn as
    a vertical battery with + at the top. W1, a USB cable, carries two power
    conductors from the battery pack to the board: a red +5 V wire on top and
    a black GND wire below, with a dashed outline around the cable section.
    In the middle, U1 is the Cytron Maker Pi RP2040 board, drawn as one
    labeled block that lists its ON/OFF power switch, RP2040 microcontroller,
    dual H-bridge motor driver and four motor test buttons. The USB 5 V and
    GND inputs are on the block's left edge; the four motor screw terminals
    (M1B, M1A, M2B, M2A) are on its right edge. On the right are two DC
    motors, M1 (Motor 1) and M2 (Motor 2), each drawn vertically. Each motor
    has a red wire and a black wire: the red wire runs from the B terminal to
    the top of the motor and the black wire returns from the bottom of the
    motor to the A terminal. Label each wire's color in text as well as
    drawing it in that color. Use the standard textbook style: white
    background, one line width, color only for the red and black wires.

Topology: BT1+ -> W1 (red, +5 V) -> U1 5V(USB); BT1- -> W1 (black) -> U1 GND.
U1 M1B -> red wire -> M1 -> black wire -> U1 M1A.
U1 M2B -> red wire -> M2 -> black wire -> U1 M2A.
Assumptions: Only the USB cable's two power conductors are drawn (the data
wires carry no current for this lab). The battery pack is drawn as a battery
even though it contains a cell plus a 5 V boost converter. The red-to-B,
black-to-A wiring matches the photo of the demo board; swapping a motor's two
wires only reverses which way it spins.

Usage:
    python3 spinner-spiral-schematic.py spinner-spiral-schematic.svg
    python3 spinner-spiral-schematic.py spinner-spiral-schematic-preview.png
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import schemdraw
import schemdraw.elements as elm

schemdraw.use("matplotlib")

INK = "#17202a"
RED = "#c62828"
BLACK = "#111111"
GRAY = "#5f6b73"

# Wire heights (y) for each net
Y_5V = 6.0       # red +5 V conductor of the USB cable
Y_GND = 2.0      # black GND conductor of the USB cable
Y_M1B = 8.0      # Motor 1: red wire
Y_M1A = 5.0      # Motor 1: black wire
Y_M2B = 3.0      # Motor 2: red wire
Y_M2A = 0.0      # Motor 2: black wire

# Column positions (x)
X_BATT = 0.0                        # BT1
X_CABLE_L, X_CABLE_R = 2.2, 4.8     # dashed outline of W1
X_BOARD_L, X_BOARD_R = 7.0, 15.0    # U1 block edges
X_MOTOR = 18.5                      # M1 and M2
Y_BOARD_BOT, Y_BOARD_TOP = -0.9, 9.0


def text(d, value, xy, *, color=INK, fontsize=11, halign="center"):
    """Place a label at a point without moving the drawing cursor."""
    d.add(elm.Label().at(xy).label(value, fontsize=fontsize, color=color,
                                   halign=halign))


def wire(d, start, end, *, color=INK, ls=None):
    """Draw a straight wire (or outline line) between two points."""
    line = elm.Line().at(start).to(end).color(color)
    if ls:
        line = line.linestyle(ls)
    d.add(line)


def build_drawing() -> schemdraw.Drawing:
    d = schemdraw.Drawing(show=False)
    d.config(unit=3.0, fontsize=11, lw=1.8, color=INK)

    # ---- BT1: USB battery pack, + at the top -------------------------------
    battery = d.add(elm.Battery().down().at((X_BATT, Y_5V)).to((X_BATT, Y_GND)))
    text(d, "+", (X_BATT - 0.45, 4.65), fontsize=13)
    text(d, "−", (X_BATT - 0.45, 3.35), fontsize=13)
    text(d, "BT1\nUSB battery pack\n(5 V output)", (X_BATT - 1.0, (Y_5V + Y_GND) / 2),
         halign="right")

    # ---- W1: USB cable, two power conductors -------------------------------
    wire(d, battery.start, (X_BOARD_L, Y_5V), color=RED)      # +5 V
    wire(d, battery.end, (X_BOARD_L, Y_GND), color=BLACK)     # GND
    text(d, "+5 V", (1.1, Y_5V + 0.4), color=RED, fontsize=10)
    text(d, "GND", (1.1, Y_GND - 0.4), fontsize=10)
    for start, end in (((X_CABLE_L, Y_GND - 0.8), (X_CABLE_R, Y_GND - 0.8)),
                       ((X_CABLE_R, Y_GND - 0.8), (X_CABLE_R, Y_5V + 0.8)),
                       ((X_CABLE_R, Y_5V + 0.8), (X_CABLE_L, Y_5V + 0.8)),
                       ((X_CABLE_L, Y_5V + 0.8), (X_CABLE_L, Y_GND - 0.8))):
        wire(d, start, end, color=GRAY, ls="--")
    text(d, "W1\nUSB cable", ((X_CABLE_L + X_CABLE_R) / 2, Y_5V + 1.55), color=GRAY,
         fontsize=10)

    # ---- U1: Cytron Maker Pi RP2040 board ----------------------------------
    corners = [(X_BOARD_L, Y_BOARD_BOT), (X_BOARD_R, Y_BOARD_BOT),
               (X_BOARD_R, Y_BOARD_TOP), (X_BOARD_L, Y_BOARD_TOP)]
    for i, corner in enumerate(corners):
        wire(d, corner, corners[(i + 1) % 4])
    x_mid = (X_BOARD_L + X_BOARD_R) / 2
    text(d, "U1\nCytron Maker Pi RP2040", (x_mid, 7.2), fontsize=12)
    text(d, "ON/OFF power switch\nRP2040 microcontroller\ndual H-bridge motor driver\n"
            "4 motor test buttons", (x_mid, 3.9), color=GRAY, fontsize=10)

    # Power input pins (left edge) and motor screw terminals (right edge)
    text(d, "5V (USB)", (X_BOARD_L + 0.3, Y_5V), fontsize=10, halign="left")
    text(d, "GND", (X_BOARD_L + 0.3, Y_GND), fontsize=10, halign="left")
    for name, y in (("M1B", Y_M1B), ("M1A", Y_M1A), ("M2B", Y_M2B), ("M2A", Y_M2A)):
        text(d, name, (X_BOARD_R - 0.35, y), fontsize=10, halign="right")
    for y in (Y_5V, Y_GND):
        d.add(elm.Dot(open=True).at((X_BOARD_L, y)))
    for y in (Y_M1B, Y_M1A, Y_M2B, Y_M2A):
        d.add(elm.Dot(open=True).at((X_BOARD_R, y)))

    # ---- M1 and M2: each motor's red wire from B, black wire back to A ------
    for motor_name, y_red, y_black in (("M1\nMotor 1", Y_M1B, Y_M1A),
                                       ("M2\nMotor 2", Y_M2B, Y_M2A)):
        wire(d, (X_BOARD_R, y_red), (X_MOTOR, y_red), color=RED)
        motor = d.add(elm.Motor().down().at((X_MOTOR, y_red)).to((X_MOTOR, y_black)))
        wire(d, motor.end, (X_BOARD_R, y_black), color=BLACK)
        text(d, "red wire", (16.75, y_red + 0.35), color=RED, fontsize=9)
        text(d, "black wire", (16.75, y_black - 0.35), fontsize=9)
        text(d, motor_name, (X_MOTOR + 1.0, (y_red + y_black) / 2), halign="left")

    return d


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="Output .svg or .png path")
    args = parser.parse_args()
    if args.output.suffix.lower() not in {".svg", ".png"}:
        parser.error("output must end in .svg or .png")
    args.output.parent.mkdir(parents=True, exist_ok=True)

    drawing = build_drawing()
    drawing.save(
        args.output,
        transparent=args.output.suffix.lower() == ".svg",
        dpi=180,
    )


if __name__ == "__main__":
    main()
