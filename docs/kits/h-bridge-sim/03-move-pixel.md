# Lesson 3: Move a Pixel

A NeoPixel strip is a row of tiny color lights. In this first lesson you
make one red dot run along the whole strip, from the first pixel to the
last, over and over.

## What you will learn

- How to tell the board where the LED strip is and how many pixels it has
- How a color is made from three numbers: red, green and blue
- How a `for` loop repeats something once for every pixel

## The code

```python
--8<-- "src/kits/h-bridge-sim/03-move-pixel.py"
```

## How it works

**Setting up the strip.** `NeoPixel(Pin(config.NEOPIXEL_PIN), config.NUMBER_PIXELS)`
creates a variable called `strip` that controls the LEDs. The pin number
and the number of pixels come from `config.py`.

**Colors.** Every color is three numbers inside parentheses:
`(red, green, blue)`. Each number goes from 0 (off) to 255 (as bright as
possible). So `(255, 0, 0)` is bright red, and `(0, 0, 0)` is off.

**Pixel numbers.** The pixels are numbered starting at **0**, not 1.
With 28 pixels, the numbers go from 0 to 27. `range(config.NUMBER_PIXELS)`
gives exactly those numbers, one at a time.

**Two steps to light a pixel.** `strip[i] = red` only changes the color
stored in the board's memory. Nothing changes on the strip until
`strip.write()` sends all the colors down the wire. That's why the program
can set the pixel back to `off` right after the pause: the change
doesn't show until the next `write()`, when the next pixel turns red.

**Forever.** `while True:` repeats everything inside it forever, so the
dot keeps running until you press **Stop**.

## Try it

1. Change `red` to green: `(0, 255, 0)`.
2. Make the dot move faster by changing `sleep(0.1)` to `sleep(0.03)`.
3. Delete the line `strip[i] = off`. What happens? Why?
