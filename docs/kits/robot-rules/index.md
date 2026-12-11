# Robot Rules

!!! tip "Showing the kit to students?"
    Print the one-page guide
    [How to Demo Robot Rules](how-to-demo.html). It walks you through setup
    and a five-minute, hands-on demo, and fits on one 8.5 × 11 sheet.

![A two-wheeled robot on a clear chassis with a purple Maker Pi RP2040 board, two yellow gear motors, a power switch and a distance sensor at the front](tof-robot.jpg){ width="400" }

Station 10 has a collision avoidance robot, like the
[Base Bot](https://dmccreary.github.io/stem-robots/kits/base-bot/20-collision-avoidance-robot/).
It has a Cytron Maker Pi RP2040 robot board, two motors and a VL53L0X
time-of-flight distance sensor at the front. At the station it sits on a
stand so its wheels spin in the air.

The robot follows one rule:

```text linenums="0"
REPEAT FOREVER:
    IF something is closer than 20 cm:
        back up
        turn left or right
    OTHERWISE:
        go forward
```

The large rule card for the table is on the second-to-last page of the
[station signs](../../stations/signs.html).

## Going Further

- The **Distance Threshold project** is an optional, more complex extra. A
  motor spins until a hand comes inside a set distance, then reverses, and a
  knob (a potentiometer) sets that distance. Watch the
  [Collision Avoidance Threshold Demo](https://www.youtube.com/watch?v=ho6Ti_M0Ucs)
  video, and see
  [Adjustable Threshold using a Potentiometer](../../activities/time-of-flight.md#adjustable-threshold-using-a-potentiometer).
  Keep the robot as the main event at Station 10.
- An [Adjusta Bot](https://dmccreary.github.io/stem-robots/kits/adjusta-bot/)
  has knobs that change its speed, turn distance and turn time, so students
  can test what happens when the rule changes.
- The
  [Collision Avoidance Arena MicroSim](https://dmccreary.github.io/stem-robots/sims/collision-avoidance-arena/)
  lets older students change the stop distance and watch a virtual robot's
  path.
