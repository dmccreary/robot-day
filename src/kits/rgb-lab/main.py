# RGB Knobs
# Three POTs control the red, green and blue brightness of a NeoPixel strip.
# Red is on pin 28, green on pin 27 and blue on pin 26.
# Turning a knob clockwise makes that color brighter.
from machine import ADC, Pin
from utime import sleep
from neopixel import NeoPixel

NEOPIXEL_PIN = 0
NUMBER_PIXELS = 10
strip = NeoPixel(Pin(NEOPIXEL_PIN), NUMBER_PIXELS)

# this is the built-in LED on the Pico which we toggle on and off to show sampling
led = Pin(25, Pin.OUT)

# ADC0 is GPIO 26, ADC1 is GPIO 27 and ADC2 is GPIO 28
red_pot = ADC(28)
green_pot = ADC(27)
blue_pot = ADC(26)

# global variables
delay = .05

def read_knob(pot):
    # read_u16() returns 0 to 65535. Shifting right 8 bits gives 0 to 255.
    # The POTs are wired backwards, so we subtract from 255 to make
    # clockwise turns give a bigger number (brighter LEDs).
    return 255 - (pot.read_u16() >> 8)

# repeat forever
while True:
    red = read_knob(red_pot)
    green = read_knob(green_pot)
    blue = read_knob(blue_pot)
    print("rgb", red, green, blue)

    # update the strip with our new values
    for i in range(NUMBER_PIXELS):
        strip[i] = (red, green, blue)
    strip.write()

    sleep(delay)
    led.toggle()
