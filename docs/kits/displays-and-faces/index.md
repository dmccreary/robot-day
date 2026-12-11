# Displays and Robot Faces

!!! tip "Showing the kit to students?"
    Print the one-page guide
    [How to Demo Displays and Robot Faces](how-to-demo.html). It walks you
    through setup and a five-minute, hands-on demo, and fits on one
    8.5 × 11 sheet.

![A round smartwatch display showing a happy robot face, wired to a Raspberry Pi Pico on a breadboard with a rainbow display cable](round-display-kit.jpg){ width="360" }

Station 7 has three kinds of displays. A display cable wires each one to a
Raspberry Pi Pico, and each Pico runs a program that draws robot faces.

| Display | What it is |
|---|---|
| OLED | A small rectangular screen, 128 × 64 pixels. Each dot makes its own white light. |
| TFT | A rectangular color screen, lit from behind. |
| Round smartwatch display | A round color screen, shaped like a smartwatch face. The photo shows the 2.1-inch one. |

## The Display Cable

All three displays talk to the Pico over **SPI**, so they all use the same
seven main wires. We bundle the wires into a display cable so students can
plug a display in without pulling a wire loose.

| Display pin | What it does | Wire color |
|---|---|---|
| GND | Ground | Black or brown |
| VCC | Power (3.3 volts) | Red |
| SCL | Clock | Orange |
| SDA | Data | Yellow |
| RES | Reset | Green |
| DC | Data or command | Blue |
| CS | Chip select | Purple |

Some displays have a few extra pins: the 2.1-inch round display uses a
ten-wire cable. See the
[Display Cable Harness](https://dmccreary.github.io/clocks-and-watches/setup/03-display-cable-harness/)
guide to build your own cables.

!!! warning
    Unplug the power before you connect or disconnect a display cable. A
    cable plugged in backwards can ruin a display.

## Learn More

The [Robot Faces](https://dmccreary.github.io/robot-faces/) book has
step-by-step labs for drawing faces in MicroPython:

- [OLED kit](https://dmccreary.github.io/robot-faces/kits/oled/)
- [1.28" round smartwatch kit](https://dmccreary.github.io/robot-faces/kits/smartwatch/)
- [2.1" round smartwatch kit](https://dmccreary.github.io/robot-faces/kits/sw-gc9b72/)
