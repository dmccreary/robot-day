# Lesson 24: Debounce the switches
#
# When a metal switch closes, its contacts bounce for a few
# thousandths of a second, so the pin flickers 0,1,0,1,0 before it
# settles. A fast program sees every flicker as a new flip.
#
# The fix is called DEBOUNCING: when a switch seems to change,
# wait a moment and read it again. Only believe the change if the
# switch still has the new value.

from machine import Pin
from time import sleep
import config

names = ["upper left", "lower left", "upper right", "lower right"]
switches = [
    Pin(config.UPPER_LEFT_SWITCH_PIN, Pin.IN, Pin.PULL_UP),
    Pin(config.LOWER_LEFT_SWITCH_PIN, Pin.IN, Pin.PULL_UP),
    Pin(config.UPPER_RIGHT_SWITCH_PIN, Pin.IN, Pin.PULL_UP),
    Pin(config.LOWER_RIGHT_SWITCH_PIN, Pin.IN, Pin.PULL_UP),
]

old_values = [1, 1, 1, 1]
print("Flip the switches...")

while True:
    for i in range(4):
        value = switches[i].value()
        if value != old_values[i]:
            sleep(0.02)                      # wait 20 thousandths of a second
            if switches[i].value() == value: # still the new value? It's real!
                if value == 0:
                    print(names[i], "closed")
                else:
                    print(names[i], "open")
                old_values[i] = value
