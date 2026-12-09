# Lesson 7: Show the six parts of the H
#
# The LED strip is bent into the shape of the letter H.
# This program colors each part of the H a different color
# so you can see which pixels belong to which part.
# It runs once and then stops.

from machine import Pin
from neopixel import NeoPixel
import config

strip = NeoPixel(Pin(config.NEOPIXEL_PIN), config.NUMBER_PIXELS)

red = (255, 0, 0)
orange = (255, 60, 0)
yellow = (255, 150, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
purple = (130, 0, 200)

# Each part: its name, its pixels, and the color to paint it
parts = [
    ("lower right",  config.LOWER_RIGHT_PIXELS,  red,    "red"),
    ("upper right",  config.UPPER_RIGHT_PIXELS,  orange, "orange"),
    ("upper left",   config.UPPER_LEFT_PIXELS,   yellow, "yellow"),
    ("lower left",   config.LOWER_LEFT_PIXELS,   green,  "green"),
    ("middle left",  config.MIDDLE_LEFT_PIXELS,  blue,   "blue"),
    ("middle right", config.MIDDLE_RIGHT_PIXELS, purple, "purple"),
]

for name, pixels, color, color_name in parts:
    print(name, "is", color_name, "- pixels", pixels)
    for p in pixels:
        strip[p] = color

strip.write()
