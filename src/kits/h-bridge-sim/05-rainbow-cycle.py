# Lesson 5: Rainbow
#
# Fill the whole strip with a rainbow and make it slowly spin.
# The colors go red -> green -> blue -> back to red.

from machine import Pin
from neopixel import NeoPixel
from time import sleep
import config

strip = NeoPixel(Pin(config.NEOPIXEL_PIN), config.NUMBER_PIXELS)

def wheel(position):
    # Turn a number from 0 to 255 into a color of the rainbow
    if position < 85:
        # red fades out while green fades in
        return (255 - position * 3, position * 3, 0)
    elif position < 170:
        # green fades out while blue fades in
        position = position - 85
        return (0, 255 - position * 3, position * 3)
    else:
        # blue fades out while red fades in
        position = position - 170
        return (position * 3, 0, 255 - position * 3)

shift = 0
while True:
    for i in range(config.NUMBER_PIXELS):
        # spread the rainbow evenly along the strip, then shift it
        position = (i * 256 // config.NUMBER_PIXELS + shift) % 256
        strip[i] = wheel(position)
    strip.write()
    shift = (shift + 1) % 256   # move the rainbow one step
    sleep(0.02)
