# Lesson 23: Read the four switches
#
# Each switch connects its pin to ground when it is closed.
# We turn on the pin's PULL_UP resistor, so the pin reads:
#   1 when the switch is open
#   0 when the switch is closed
#
# This program prints a message every time a switch changes.
# Watch closely: sometimes one flip prints more than one message!
# That is called "switch bounce" - see lesson 24.

from machine import Pin
import config

names = ["upper left", "lower left", "upper right", "lower right"]
switches = [
    Pin(config.UPPER_LEFT_SWITCH_PIN, Pin.IN, Pin.PULL_UP),
    Pin(config.LOWER_LEFT_SWITCH_PIN, Pin.IN, Pin.PULL_UP),
    Pin(config.UPPER_RIGHT_SWITCH_PIN, Pin.IN, Pin.PULL_UP),
    Pin(config.LOWER_RIGHT_SWITCH_PIN, Pin.IN, Pin.PULL_UP),
]

# Remember the last value of each switch so we can spot changes
old_values = [1, 1, 1, 1]
print("Flip the switches...")

while True:
    for i in range(4):
        value = switches[i].value()
        if value != old_values[i]:
            if value == 0:
                print(names[i], "closed")
            else:
                print(names[i], "open")
            old_values[i] = value
