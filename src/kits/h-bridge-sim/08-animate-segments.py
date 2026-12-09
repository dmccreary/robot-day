# Lesson 8: Walk through each part of the H
#
# A dot walks through the pixels of one part of the H,
# then the next part, and so on, using a different color
# for each part.

from machine import Pin
from neopixel import NeoPixel
from time import sleep
import config

strip = NeoPixel(Pin(config.NEOPIXEL_PIN), config.NUMBER_PIXELS)

off = (0, 0, 0)

parts = [
    ("lower right",  config.LOWER_RIGHT_PIXELS,  (255, 0, 0)),
    ("upper right",  config.UPPER_RIGHT_PIXELS,  (255, 60, 0)),
    ("upper left",   config.UPPER_LEFT_PIXELS,   (255, 150, 0)),
    ("lower left",   config.LOWER_LEFT_PIXELS,   (0, 255, 0)),
    ("middle left",  config.MIDDLE_LEFT_PIXELS,  (0, 0, 255)),
    ("middle right", config.MIDDLE_RIGHT_PIXELS, (130, 0, 200)),
]

while True:
    for name, pixels, color in parts:
        print(name)
        for p in pixels:
            strip[p] = color
            strip.write()
            sleep(0.2)
            strip[p] = off
