# Spinner Spiral

![](./spinner-spirals-top-view.jpg)

This lab we will show how the test button on the Cytron RP2040 board can be used to test the motor connections and also show
how the direction of the motor spin can be viewed using a special
spiral pattern printed on the motor hubs.

!!! tip "Showing the kit to students?"
    Print the one-page guide
    [How to Demo the Spinner Spiral](how-to-demo.html). It walks you
    through setup and a five-minute, hands-on demo, and fits on one
    8.5 × 11 sheet.

## Hardware Required

1. Cytron board
2. 2 DC Hobby motors
3. 2 1-inch disks
4. 2 [spinner spiral patterns](spinner-spirals.html)
5. USB battery pack
6. USB cable

## Circuit Diagram

<figure>
  <img src="spinner-spiral-schematic.svg" width="760"
       alt="Schematic: a USB battery pack sends +5 volts and ground through a USB cable to the Cytron Maker Pi RP2040 board. On the right side of the board, Motor 1 connects to terminal M1B with a red wire and M1A with a black wire, and Motor 2 connects to M2B with a red wire and M2A with a black wire.">
  <figcaption>The USB battery pack powers the board through the USB cable. Each
    motor's red wire goes to its B terminal and its black wire to its A
    terminal.</figcaption>
</figure>

## The Motor Driver Chip

One small chip drives both motors: the black 16-pin chip between the four
motor test buttons. Inside it are two H-bridges, one for each motor, like the
one in the [H-Bridge Simulator](../h-bridge-sim/index.md).

Cytron's
[Maker Pi RP2040 datasheet](https://docs.google.com/document/d/1DJASwxgbattM37V4AIlJVR4pxukq0up25LppA8-z_AY)
does not give the chip's part number. Hardware reviews, such as
[Tom's Hardware's review of the board](https://www.tomshardware.com/uk/reviews/cytron-maker-pi-rp2040-review),
identify it as the **MX1508** dual-channel H-bridge motor driver.

The datasheet (Rev 1.2, January 2022) lists these specifications for the
motor driver:

| Specification | Value |
|---|---|
| Motor channels | 2 (Motor 1 and Motor 2) |
| Current per channel | 1 A continuous, 1.5 A peak (for less than 5 seconds) |
| Motor voltage | Same as the power source. On USB power alone, about 0.4 V below the USB voltage. |
| Maximum PWM frequency | 20 kHz |
| Control pins | M1A = GP8, M1B = GP9, M2A = GP10, M2B = GP11 |

### Truth Table

| Input A (GP8 / GP10) | Input B (GP9 / GP11) | Motor |
|---|---|---|
| Low | Low | Brake |
| High | Low | Forward |
| Low | High | Backward |
| High | High | Coast (both outputs open) |

Which way is "forward" depends on how the motor is wired. Swapping a motor's
two wires in its screw terminal reverses its direction.

### Test Buttons and Status Lights

Each motor has two test buttons, A and B. Holding one runs that motor at
full speed in one direction, with no program needed. Each motor also has two
status lights, one for each direction, that turn on while the motor is
running.