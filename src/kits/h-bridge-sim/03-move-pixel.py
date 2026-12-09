# Lesson 3: Move one red pixel along the LED strip
#
# A NeoPixel strip is a row of tiny color lights.
# Each light has a number, starting at 0.
# This program turns on one light at a time so a red dot
# runs from the first pixel to the last one, over and over.

from machine import Pin
from neopixel import NeoPixel
from time import sleep
import config

# Tell the board which pin the strip is on and how many pixels it has
strip = NeoPixel(Pin(config.NEOPIXEL_PIN), config.NUMBER_PIXELS)

# A color is three numbers: (red, green, blue), each from 0 to 255
red = (255, 0, 0)
off = (0, 0, 0)

while True:
    for i in range(config.NUMBER_PIXELS):
        strip[i] = red    # turn pixel number i red
        strip.write()     # send the colors to the strip
        sleep(0.1)        # wait 1/10 of a second
        strip[i] = off    # turn it back off before moving on
