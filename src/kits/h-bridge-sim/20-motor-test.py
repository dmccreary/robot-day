# Lesson 20: Test the motor
#
# The motor driver has two inputs. Power on the FORWARD input
# spins the motor one way. Power on the REVERSE input spins it
# the other way. Power on neither stops it.
#
# We use PWM ("pulse width modulation") to control how much power
# the motor gets: the pin is switched on and off very quickly, and
# the duty number (0 to 65535) says how much of the time it is on.
#
# This program repeats: forward 2 seconds, stop 1 second,
# reverse 2 seconds, stop 3 seconds.
# Press Stop (or Ctrl-C) to end it - the motor always stops.

from machine import Pin, PWM
from time import sleep
import config

motor_forward = PWM(Pin(config.MOTOR_FORWARD_PIN), freq=config.MOTOR_PWM_FREQUENCY, duty_u16=0)
motor_reverse = PWM(Pin(config.MOTOR_REVERSE_PIN), freq=config.MOTOR_PWM_FREQUENCY, duty_u16=0)

def stop():
    motor_forward.duty_u16(0)
    motor_reverse.duty_u16(0)

def forward():
    stop()   # always turn the other side off first
    motor_forward.duty_u16(config.POWER_LEVEL)

def reverse():
    stop()
    motor_reverse.duty_u16(config.POWER_LEVEL)

try:
    while True:
        print("forward")
        forward()
        sleep(2)

        print("stop")
        stop()
        sleep(1)

        print("reverse")
        reverse()
        sleep(2)

        print("stop")
        stop()
        sleep(3)
finally:
    # This runs when the program ends for any reason
    stop()
    print("Motor stopped")
