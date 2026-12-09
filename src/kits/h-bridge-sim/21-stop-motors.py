from machine import Pin, PWM
from utime import sleep
import config

MAX_POWER_LEVEL = config.MAX_POWER_LEVEL
# motor pins come from config.py
FORWARD_PIN = config.MOTOR_FORWARD_PIN
REVERSE_PIN = config.MOTOR_REVERSE_PIN

forward = PWM(Pin(FORWARD_PIN))
reverse = PWM(Pin(REVERSE_PIN))

# set the PWM frequency
forward.freq(config.MOTOR_PWM_FREQUENCY)
reverse.freq(config.MOTOR_PWM_FREQUENCY)

# turn off the PWM
reverse.duty_u16(0)
forward.duty_u16(0)
