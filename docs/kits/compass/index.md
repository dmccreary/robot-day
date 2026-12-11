# Compass Kits

!!! tip "Showing the kits to students?"
    Print the one-page guide
    [How to Demo the Compass Kits](how-to-demo.html). It walks you through
    setup and a five-minute, hands-on demo for both kits, and fits on one
    8.5 × 11 sheet.

Station 6 has two digital compasses. Each one has an **HMC5883L
magnetometer**, a chip that measures Earth's magnetic field, and a
Raspberry Pi Pico that turns those readings into a heading and draws a
needle that points north. Neither one has any moving parts.

| Kit | Screen | Starting it up |
|-----|--------|----------------|
| [Compass Lab](https://dmccreary.github.io/stem-robots/kits/compass-hmc5883l/) | 128×64 OLED with a round dial and a needle | It saves its calibration, so it starts right up. Hold Button A to calibrate again. |
| [Smartwatch Compass](https://dmccreary.github.io/stem-robots/kits/smartwatch-compass-hmc5883l/) | Round GC9A01 color screen with a needle and a heading, like "E 90" | Calibrates at every power-up: turn it flat in a full circle, then point its top north and hold still. |

## Calibrating

Each kit is calibrated in up to two steps:

1. **Turn it in a full circle.** Nearby metal and magnets add a steady push
   to every reading. Turning the kit flat through a full circle lets the
   program find that push and subtract it.
2. **Point it north (Smartwatch Compass only).** The compass chip sits at
   its own angle on its little board. Pointing the top of the kit north lets
   the program measure that angle and correct for it.

!!! warning "Keep it away from magnets and metal"
    Laptops, phones, speakers, magnets, motors and metal table legs all pull
    the needle off north. Set the compass kits up at the end of the table,
    away from any laptops.

## Going Further

Both kits are step-by-step labs on the STEM Robots site. Students start
by scanning the I2C bus, read the raw magnetic numbers, use trigonometry
(`atan2`) to turn them into an angle, and finish by drawing the live
compass dial.
