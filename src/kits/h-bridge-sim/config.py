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

# The strip is laid out in the shape of the letter H.
# These lists say which pixels make up each part of the H.
# The first pixel in each list is the one closest to where the strip
# starts, so the order matches the way the strip is wired.
#
#        UPPER LEFT          UPPER RIGHT
#        10 (top)             9 (top)
#        11                   8
#        12                   7
#        13                   6
#        14                   5
#          20 21 22 23 24 25 26 27     <- MIDDLE (the motor)
#        15                   4
#        16                   3
#        17                   2
#        18                   1
#        19 (bottom)          0 (bottom)
#        LOWER LEFT          LOWER RIGHT
#
LOWER_RIGHT_PIXELS = [0, 1, 2, 3, 4]
UPPER_RIGHT_PIXELS = [5, 6, 7, 8, 9]
UPPER_LEFT_PIXELS = [10, 11, 12, 13, 14]
LOWER_LEFT_PIXELS = [15, 16, 17, 18, 19]
MIDDLE_LEFT_PIXELS = [20, 21, 22, 23]
MIDDLE_RIGHT_PIXELS = [24, 25, 26, 27]

# The pixels that current flows through, in the order it flows.
# FORWARD:  down the upper left, left-to-right through the motor,
#           then down the lower right to ground.
FORWARD_PATH = [10, 11, 12, 13, 14,
                20, 21, 22, 23, 24, 25, 26, 27,
                4, 3, 2, 1, 0]
# REVERSE:  down the upper right, right-to-left through the motor,
#           then down the lower left to ground.
REVERSE_PATH = [9, 8, 7, 6, 5,
                27, 26, 25, 24, 23, 22, 21, 20,
                15, 16, 17, 18, 19]

# ---------------------------------------------------------------------------
# H-bridge switches
# Each switch connects its pin to GND (ground) when it is closed.
# The programs turn on the pin's internal "pull-up" resistor, so a pin
# reads 1 when its switch is open and 0 when its switch is closed.
# ---------------------------------------------------------------------------
UPPER_LEFT_SWITCH_PIN = 2
LOWER_LEFT_SWITCH_PIN = 3
UPPER_RIGHT_SWITCH_PIN = 14
LOWER_RIGHT_SWITCH_PIN = 13

# ---------------------------------------------------------------------------
# Motor driver - MOTOR 2 port (M2A = GP10, M2B = GP11)
# MOTOR 1 (GP8/GP9) is not used: on this board its GP8 forward signal does
# not reach the motor driver, so the motor only turned one way.
# ---------------------------------------------------------------------------
MOTOR_FORWARD_PIN = 10
MOTOR_REVERSE_PIN = 11
MOTOR_PWM_FREQUENCY = 50
MAX_POWER_LEVEL = 65535  # the largest number PWM accepts: always on
POWER_LEVEL = 30000      # how fast the motor runs, 0 to MAX_POWER_LEVEL
