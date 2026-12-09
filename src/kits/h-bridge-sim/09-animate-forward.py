# Lesson 9: Follow the current going FORWARD
#
# When the motor runs forward, electricity flows down the
# upper left side, through the motor from left to right,
# and down the lower right side to ground.
# config.FORWARD_PATH lists those pixels in that order.
# This program moves a blue dot along that path.

from machine import Pin
from neopixel import NeoPixel
from time import sleep
import config

strip = NeoPixel(Pin(config.NEOPIXEL_PIN), config.NUMBER_PIXELS)

blue = (0, 0, 255)
off = (0, 0, 0)

while True:
    for p in config.FORWARD_PATH:
        strip[p] = blue
        strip.write()
        sleep(0.1)
        strip[p] = off
