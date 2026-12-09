# Hardware configuration for the Cytron Maker Pi RP2040
# H-Bridge Simulator: four switches, a 28-pixel NeoPixel strip that draws
# the current flow, and a real DC motor.
# Every program in this folder imports this file instead of repeating pin
# numbers, so the whole kit only needs to be described in one place.

# ---------------------------------------------------------------------------
# NeoPixel LED strip that draws the H-bridge
# ---------------------------------------------------------------------------
NEOPIXEL_PIN = 12
NUMBER_PIXELS = 28

# First and last pixel of each of the six parts of the H-bridge:
# lower right, upper right, upper left, lower left, middle right, middle left
SEGMENTS = [[0, 4], [5, 9], [10, 14], [15, 19], [20, 23], [24, 27]]

# ---------------------------------------------------------------------------
# H-bridge switches (closed = connected to GND, using the internal pull-ups)
# ---------------------------------------------------------------------------
UL_SWITCH_PIN = 2   # upper left
LL_SWITCH_PIN = 3   # lower left
UR_SWITCH_PIN = 14  # upper right
LR_SWITCH_PIN = 13  # lower right

# ---------------------------------------------------------------------------
# Motor driver - MOTOR 2 port (M2A = GP10, M2B = GP11)
# MOTOR 1 (GP8/GP9) is not used: on this board its GP8 forward signal does
# not reach the motor driver, so the motor only turned one way.
# ---------------------------------------------------------------------------
MOTOR_FORWARD_PIN = 10
MOTOR_REVERSE_PIN = 11
MOTOR_PWM_FREQUENCY = 50
MAX_POWER_LEVEL = 65025
POWER_LEVEL = 30000  # running speed, 0 to MAX_POWER_LEVEL

# ---------------------------------------------------------------------------
# Status LED used by the switch test programs
# ---------------------------------------------------------------------------
BUILTIN_LED_PIN = 25
