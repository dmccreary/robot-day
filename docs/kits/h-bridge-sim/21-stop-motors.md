# Lesson 21: Stop the Motor

If a program ends while the motor is running, the motor can keep going by
itself. This tiny program turns the motor off. Keep it handy!

## The code

```python
--8<-- "src/kits/h-bridge-sim/21-stop-motors.py"
```

## How it works

It sets up both motor pins with PWM and sets both duties to 0, so neither
side of the motor driver gets any power. Then the program ends.

!!! tip
    Unplugging the USB cable also stops the motor, because it cuts the
    power to the whole board.
