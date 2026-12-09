# Lesson 11: Show the current flowing
#
# Real current is not one dot - it is a steady stream.
# Here we light every third pixel along the path and shift the
# pattern one step at a time, so a stream of dots seems to flow.
#
# The trick is the % sign (remainder). (i - step) % 3 is 0 for
# every third pixel. Each time step goes up by one, the lit pixels
# move one place further along the path.

from machine import Pin
from neopixel import NeoPixel
from time import sleep
import config

strip = NeoPixel(Pin(config.NEOPIXEL_PIN), config.NUMBER_PIXELS)

blue = (0, 0, 255)
green = (0, 255, 0)
off = (0, 0, 0)

def draw_current(path, color, step):
    # Light every third pixel of the path, shifted by step
    strip.fill(off)
    for i in range(len(path)):
        if (i - step) % 3 == 0:
            strip[path[i]] = color
    strip.write()

while True:
    print("forward")
    for step in range(30):
        draw_current(config.FORWARD_PATH, blue, step)
        sleep(0.15)
    print("reverse")
    for step in range(30):
        draw_current(config.REVERSE_PATH, green, step)
        sleep(0.15)
