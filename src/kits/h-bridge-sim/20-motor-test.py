# This MicroPython program turns the DC motor:
# 1. forward for 2 seconds
# 2. stop for 1 second
# 3. reverse for 2 seconds
# 4. stop for 3 seconds
# and repeats

from machine import Pin, PWM
from utime import sleep

# MAX_POWER_LEVEL = 65025
MAX_POWER_LEVEL = 25000

# lower right pins with USB on top
RIGHT_FORWARD_PIN = 8
RIGHT_REVERSE_PIN = 9

# setup the pins
forward = PWM(Pin(RIGHT_FORWARD_PIN))
reverse = PWM(Pin(RIGHT_REVERSE_PIN))

# set the PWM frequency to 50 Hz
forward.freq(50)
reverse.freq(50)

def stop():
    reverse.duty_u16(0)
    forward.duty_u16(0)

def main():
    while True:
        print('forward')
        forward.duty_u16(MAX_POWER_LEVEL)
        reverse.duty_u16(0)
        sleep(2)

        print('stop')
        stop()
        sleep(1)

        print('reverse')
        reverse.duty_u16(MAX_POWER_LEVEL)
        forward.duty_u16(0)
        sleep(2)

        print('stop')
        stop()
        sleep(3)
        
try:
    main()
except KeyboardInterrupt:
    print('Got ctrl-c')
finally:
    # Optional cleanup code
    print('Cleaning up')
    print('Powering down all motors now.')
    stop()