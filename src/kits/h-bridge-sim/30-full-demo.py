# Lesson 30: The full H-bridge demo - switches, LEDs AND the motor
#
# This is lesson 25 plus the real motor:
#
#   upper left  + lower right  -> FORWARD  (blue current, motor spins one way)
#   upper right + lower left   -> REVERSE  (green current, motor spins the other way)
#   both switches on one side  -> SHORT CIRCUIT! (red, motor stays off)
#   anything else              -> no path for the current, motor off
#
# main.py runs this same program automatically when the board starts.

from machine import Pin, PWM
from neopixel import NeoPixel
from time import sleep
import config

strip = NeoPixel(Pin(config.NEOPIXEL_PIN), config.NUMBER_PIXELS)

upper_left = Pin(config.UPPER_LEFT_SWITCH_PIN, Pin.IN, Pin.PULL_UP)
lower_left = Pin(config.LOWER_LEFT_SWITCH_PIN, Pin.IN, Pin.PULL_UP)
upper_right = Pin(config.UPPER_RIGHT_SWITCH_PIN, Pin.IN, Pin.PULL_UP)
lower_right = Pin(config.LOWER_RIGHT_SWITCH_PIN, Pin.IN, Pin.PULL_UP)

motor_forward = PWM(Pin(config.MOTOR_FORWARD_PIN), freq=config.MOTOR_PWM_FREQUENCY, duty_u16=0)
motor_reverse = PWM(Pin(config.MOTOR_REVERSE_PIN), freq=config.MOTOR_PWM_FREQUENCY, duty_u16=0)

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

def motor_stop():
    motor_forward.duty_u16(0)
    motor_reverse.duty_u16(0)

def motor_go_forward():
    motor_stop()   # always turn the other side off first
    motor_forward.duty_u16(config.POWER_LEVEL)

def motor_go_reverse():
    motor_stop()
    motor_reverse.duty_u16(config.POWER_LEVEL)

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

try:
    while True:
        state = what_is_happening()

        # When the state changes: print it and set the motor
        if state != last_state:
            print(state)
            if state == "forward":
                motor_go_forward()
            elif state == "reverse":
                motor_go_reverse()
            else:
                motor_stop()
            last_state = state

        # Every time around the loop: draw the LEDs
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
finally:
    # This runs when the program ends for any reason (like pressing Stop),
    # so the motor never keeps running on its own
    motor_stop()
    strip.fill(off)
    strip.write()
    print("Motor stopped")
