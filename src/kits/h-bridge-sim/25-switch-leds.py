# Lesson 25: The switches control the LEDs
#
# Now we put it all together - except the motor (that's lesson 30).
# Close switches to make a path for the current:
#
#   upper left  + lower right  -> FORWARD  (blue current flows)
#   upper right + lower left   -> REVERSE  (green current flows)
#   both switches on one side  -> SHORT CIRCUIT! (that side turns red)
#
# A short circuit connects power straight to ground with nothing in
# between. In a real H-bridge that would make parts very hot, so we
# show it in red.

from machine import Pin
from neopixel import NeoPixel
from time import sleep
import config

strip = NeoPixel(Pin(config.NEOPIXEL_PIN), config.NUMBER_PIXELS)

upper_left = Pin(config.UPPER_LEFT_SWITCH_PIN, Pin.IN, Pin.PULL_UP)
lower_left = Pin(config.LOWER_LEFT_SWITCH_PIN, Pin.IN, Pin.PULL_UP)
upper_right = Pin(config.UPPER_RIGHT_SWITCH_PIN, Pin.IN, Pin.PULL_UP)
lower_right = Pin(config.LOWER_RIGHT_SWITCH_PIN, Pin.IN, Pin.PULL_UP)

red = (255, 0, 0)
green = (0, 255, 0)
blue = (0, 0, 255)
off = (0, 0, 0)

LEFT_SIDE = config.UPPER_LEFT_PIXELS + config.LOWER_LEFT_PIXELS
RIGHT_SIDE = config.UPPER_RIGHT_PIXELS + config.LOWER_RIGHT_PIXELS

def is_closed(switch):
    # A closed switch connects the pin to ground, so it reads 0
    return switch.value() == 0

def light(pixels, color):
    for p in pixels:
        strip[p] = color

def draw_current(path, color, step):
    # Light every third pixel of the path, shifted by step (see lesson 11)
    for i in range(len(path)):
        if (i - step) % 3 == 0:
            strip[path[i]] = color

def what_is_happening():
    # Look at the switches and decide what the H-bridge is doing.
    # The short circuits are checked first because they are the most
    # important to catch.
    ul = is_closed(upper_left)
    ll = is_closed(lower_left)
    ur = is_closed(upper_right)
    lr = is_closed(lower_right)

    if ul and ll and ur and lr:
        return "short circuit on both sides"
    elif ul and ll:
        return "short circuit on the left"
    elif ur and lr:
        return "short circuit on the right"
    elif ul and lr:
        return "forward"
    elif ur and ll:
        return "reverse"
    else:
        return "off"

step = 0
last_state = ""

while True:
    state = what_is_happening()

    # Only print when something changes
    if state != last_state:
        print(state)
        last_state = state

    # Draw this moment's picture, then send it to the strip
    strip.fill(off)
    if state == "short circuit on both sides":
        light(LEFT_SIDE, red)
        light(RIGHT_SIDE, red)
    elif state == "short circuit on the left":
        light(LEFT_SIDE, red)
    elif state == "short circuit on the right":
        light(RIGHT_SIDE, red)
    elif state == "forward":
        draw_current(config.FORWARD_PATH, blue, step)
    elif state == "reverse":
        draw_current(config.REVERSE_PATH, green, step)
    strip.write()

    step = step + 1
    sleep(0.15)
