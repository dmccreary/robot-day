# This MicroPython program turns the DC motor:
# 1. forward for 2 seconds
# 2. stop for 1 second
# 3. reverse for 2 seconds
# 4. stop for 3 seconds
# and repeats

from machine import Pin, PWM
from utime import sleep
import config

# all pins and power levels come from config.py
POWER_LEVEL = config.POWER_LEVEL

MOTOR_FORWARD_PIN = config.MOTOR_FORWARD_PIN
MOTOR_REVERSE_PIN = config.MOTOR_REVERSE_PIN

# setup the pins
forward = PWM(Pin(MOTOR_FORWARD_PIN))
reverse = PWM(Pin(MOTOR_REVERSE_PIN))

# set the PWM frequency
forward.freq(config.MOTOR_PWM_FREQUENCY)
reverse.freq(config.MOTOR_PWM_FREQUENCY)

def stop():
    reverse.duty_u16(0)
    forward.duty_u16(0)

def main():
    while True:
        print('forward')
        forward.duty_u16(POWER_LEVEL)
        reverse.duty_u16(0)
        sleep(2)

        print('stop')
        stop()
        sleep(1)

        print('reverse')
        reverse.duty_u16(POWER_LEVEL)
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