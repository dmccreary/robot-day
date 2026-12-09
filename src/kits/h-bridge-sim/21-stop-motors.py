# Lesson 21: Stop the motor
#
# If a program ends while the motor is running, the motor can keep
# going. Run this program to turn it off.

from machine import Pin, PWM
import config

motor_forward = PWM(Pin(config.MOTOR_FORWARD_PIN), freq=config.MOTOR_PWM_FREQUENCY, duty_u16=0)
motor_reverse = PWM(Pin(config.MOTOR_REVERSE_PIN), freq=config.MOTOR_PWM_FREQUENCY, duty_u16=0)

motor_forward.duty_u16(0)
motor_reverse.duty_u16(0)
print("Motor stopped")
