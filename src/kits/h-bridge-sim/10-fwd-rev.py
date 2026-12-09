# Lesson 10: Forward, then reverse - using a function
#
# REVERSE current flows down the upper right side, through the
# motor from right to left, and down the lower left side.
#
# Moving a dot along a path is the same job for both directions,
# so we write it once as a FUNCTION and use it twice.

from machine import Pin
from neopixel import NeoPixel
from time import sleep
import config

strip = NeoPixel(Pin(config.NEOPIXEL_PIN), config.NUMBER_PIXELS)

blue = (0, 0, 255)
green = (0, 255, 0)
off = (0, 0, 0)

def move_dot(path, color):
    # Move one dot of this color along every pixel in the path
    for p in path:
        strip[p] = color
        strip.write()
        sleep(0.1)
        strip[p] = off
    strip.write()

while True:
    print("forward")
    move_dot(config.FORWARD_PATH, blue)
    print("reverse")
    move_dot(config.REVERSE_PATH, green)
