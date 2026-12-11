# TODO: Make the Time-of-Flight Demo Code Consistent

The kit page, the How to Demo guide and the code they point to describe
different programs. Come back and make them match.

## What doesn't match

- **The kit page links the wrong program.** [index.md](index.md) links
  `tof-oled-display-test.py` in the
  [learning-micropython repo](https://github.com/dmccreary/learning-micropython/tree/main/src/sensors/time-of-flight).
  That program only shows `Distance:` and a number. It does not draw a chart.
- **The guide describes the chart program.** [how-to-demo.html](how-to-demo.html)
  and the kit page's writeup describe a scrolling chart. That matches
  `draw-tof-chart-v2.py`:
    - a closer hand draws lower;
    - the line tops out at about 30 cm;
    - the chart pauses when nothing is in front of the sensor.
- **The two programs use different pins.**
    - `tof-oled-display-test.py` (Pico breadboard): display on SPI pins CS=1,
      SCL=2, SDA=3, DC=4, RES=5; sensor on I2C 1, GP18/GP19.
    - `draw-tof-chart-v2.py` (Cytron Maker Pi RP2040): display on SCL=2,
      SDA=3, RES=4, DC=5, CS=6; sensor on I2C 0, GP0/GP1.
- **NeoPixels and speaker.** The kit page says the build has NeoPixel LEDs
  and a speaker. `draw-tof-chart-v2.py` imports `NeoPixel` and `PWM` but
  never uses them.

## To do

1. Check which program is saved as `main.py` on the box.
2. Copy that program into this repo at `src/kits/time-of-flight/`, as the
   H-Bridge Simulator kit does, and link it from the kit page.
3. Remove the unused imports, or use the NeoPixels and speaker and add them
   to the guide.
4. Decide whether the chart should also print the distance in cm. A number
   would let older students try a "hold your hand exactly 10 cm away"
   challenge.
5. Re-check the guide's troubleshooting tips against the final code, and
   confirm the toggle on the front is the power switch.
6. Update the pins in the kit page if the box moves to a Raspberry Pi Pico.

## The other sensor kits at Table 3

Station 6 (Sensors) on Table 3 has three sensor kits, not just this one:

1. **Time-of-Flight Lab** (this kit): measures distance with light.
2. **Compass kit**: an HMC5883L magnetometer that senses Earth's magnetic
   field and shows which way is north. Confirm which build goes on the
   table: the
   [Compass Lab](https://dmccreary.github.io/stem-robots/kits/compass-hmc5883l/)
   (OLED dial) or the
   [Smartwatch Compass Kit](https://dmccreary.github.io/stem-robots/kits/smartwatch-compass-hmc5883l/)
   (round watch-style screen).
3. **Tilt-a-Rainbow**: an accelerometer that feels which way is down and
   rolls the lights on an 8×8 LED matrix. See the
   [Tilt-a-Rainbow kit](https://dmccreary.github.io/moving-rainbow/kits/8x8-matrix-accel/).

### To do

1. Confirm which compass build goes on the table, then link it from the
   Station 6 kit list in the [stations guide](../../stations/index.md). The
   Station 6 section already describes all three kits.
2. Write a one-page How to Demo guide for the compass kit and one for the
   Tilt-a-Rainbow, in the same style as this kit's guide.
