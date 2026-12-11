# Robot Day Stations
(DRAFT for Dec. 12th event at The Bakken Museum)

This page lays out ten hands-on stations for a Robot Day in a 30 × 10 foot
classroom next to a Makerspace. Five six-foot tables hold two stations each.
Each station takes three to five minutes. A student who does a station's
challenge gets a checkmark on their checklist. The path ends at the
[Robot Corral](../glossary.md#robot-corral), where robots drive themselves
using everything the students just learned.

We will be in the classroom space on the first floor.  Our space will be the West Classroom space next to the makerspace.  The suggestion was about 30 feet by 10 feet but there might be some flexibility based on how many other groups there are.

![Bakken First Floor Map](./bakken-first-floor-map.png)

The stations tell one story, in order:

1. **Power.** A battery makes a motor spin.
2. **Direction.** A robot reverses a motor with switches.
3. **Control.** A chip does the switching, fast enough to set the speed.
4. **Sensing.** Sensors tell the robot what is around it.
5. **Expression.** Displays and speakers let the robot show and say what it
   is thinking.
6. **Putting it together.** A gadget and a robot built from the same parts.

!!! tip "Printables"
    - [Student checklist](checklist.html): four quarter-sheet checklists per
      page.
    - [Station signs](signs.html): ten station signs, two per page, plus the
      robot's rule card and the Table 1 tally sheet.

## The Ten Stations at a Glance

| # | Station | Table | The checkmark challenge |
|---|---|---|---|
| 1 | [Welcome and Check-In](#station-1-welcome-and-check-in) | 1 | Write your name on the checklist |
| 2 | [Make It Spin](#station-2-make-it-spin-motors-and-circuits) | 1 | Build a motor circuit, then make the motor spin the other way |
| 3 | [Motor Direction](#station-3-motor-direction-h-bridge-simulator) | 2 | Use the H-bridge switches to spin the motor both ways |
| 4 | [Motor Driver](#station-4-motor-driver-spinner-spiral) | 2 | Spin each motor both ways with the test buttons |
| 5 | [Motor Speed](#station-5-motor-speed-pwm) | 3 | Turn the knob and find which part of the wave changes |
| 6 | [Sensors](#station-6-sensors) | 3 | Hold your hand 10 cm from the distance sensor |
| 7 | [Displays and Robot Faces](#station-7-displays-and-robot-faces) | 4 | Pick the right face for a robot's mood |
| 8 | [Listen and Talk](#station-8-listen-and-talk-microphones-and-sound) | 4 | Whistle or hum to move the sound peak from low to high |
| 9 | [Study Buddy](#station-9-study-buddy) | 5 | Record your voice and hear it played back |
| 10 | [Robot Rules](#station-10-robot-rules-collision-avoidance) | 5 | Make the robot turn with your hand, and say its rule |
| — | [Robot Corral](#the-robot-corral) | corner | Watch the robots drive themselves (no checkmark) |

## Room Layout

![Floor plan of a 30 by 10 foot room. Tables 2 to 5 run along the back wall with stations 3 to 10. The Robot Corral is in the back right corner by the exterior door. Table 1, with stations 1 and 2, is on the Makerspace side by the entrance.](floor-plan.svg)

We recommend **four tables along the back wall, one table on the Makerspace
side, and the Robot Corral in the corner by the exterior door.** The drawing
is roughly to scale. Check the spacing when you set up.

- **The corral fits best in a corner.** Two real walls make two sides of the
  fence, so robots can't escape into the walkway and nobody steps on them. A
  6-foot corral in the middle of a 10-foot room would leave only about 4 feet
  to walk around it.
- **The path runs one way.** Students start at Table 1, cross to Table 2,
  and work left to right along the back wall to the corral. Then they walk
  back along the Makerspace side to Table 1 for their badge.
- **The Welcome table faces the Makerspace.** Families walking by see the
  checklists and the badges, and the greeter can invite them in.

Setup tips:

- Pull the back-wall tables about 18 inches away from the wall so volunteers
  can stand behind their stations. Students stand in front.
- Four 6-foot tables and a 6-foot corral use all 30 feet of the back wall. If
  the room is shorter, use a 5-foot corral.
- Keep the exterior door and the floor in front of it clear. The corral fence
  must not block the door.
- Tape the cardboard corral fence to the floor so it stays up when students
  lean on it.

The other layout, with three tables on the back wall, two on the Makerspace
side and the corral out in the open, also works. Put Tables 1 and 2 on the
Makerspace side and Tables 3 to 5 on the back wall, and keep the same station
order. Use it if the back wall turns out to be too short for four tables and
the corral.

## How Every Station Works

- **The student's hands do the work.** Volunteers point, ask and explain. The
  student connects the wires, presses the buttons and turns the knobs.
- **Predict first, then try.** Before each step, ask the student what they
  think will happen. A wrong guess they fix themselves teaches more than a
  right answer you give them.
- **The checkmark is for trying, not for passing.** Help is fine, and parents
  can help too. Robot Day is about
  [exploration, not competition](../exploration-not-competition.md).
- **Three minutes when there's a line, five when it's quiet.** Each station
  has a short core and an *If there's time* extra. Skip the extra when
  students are waiting.
- **End with the hand-off.** Each station ends with one line that points to
  the next station, so the ten stations feel like one story.

## Table 1: Welcome

### Station 1: Welcome and Check-In

**Kit:** Student checklists, pencils, the badge box and a tally sheet.

**Big idea:** Every robot needs power, motors, sensors, a brain, a way to
talk to you, and rules to follow. Today you'll try each one.

**The engagement (1 to 2 minutes):**

1. The greeter brings the student over. See the
   [greeting dialog](../process.md#sample-greeting-dialog).
2. **Say:** "Write your name at the top. Each station has a challenge. When
   you finish it, the helper there gives you a checkmark."
3. Check off Station 1 right away. **Say:** "Look, you already have one!"
   A student who starts with one box checked feels like they're on their way.
4. Show the badge box. **Say:** "Finish all ten and come back here to pick
   your badge."
5. Point to the corral. **Say:** "At the end you'll see robots that drive
   themselves. By then, you'll know how they work!"
6. **Hand-off:** Send the student to Station 2, the other half of this table.

**Checkmark when** the student writes their name on the checklist.

**Setup tip:** Make a tally mark for each checklist you hand out and each
badge you give. At the end of the day you'll know how many students came and
how many finished.

### Station 2: Make It Spin (Motors and Circuits)

**Kit:** A two-AA battery pack, a small DC hobby motor with a tape flag on
its shaft, two alligator clip leads, and an optional current meter for older
students. Print the one-page
[How to Demo](../kits/make-it-spin/how-to-demo.html) guide for the volunteer.
See [Motors](../activities/motors.md) and
[Batteries](../activities/batteries.md).

**Big idea:** Electricity has to flow in a loop, out of the battery, through
the motor and back, to make the motor spin.

**The engagement:**

1. **Ask:** "What do you think we need to make this motor spin?" Hand the
   student the clip leads.
2. Have the student connect one wire from the battery to the motor.
   **Ask:** "Is it spinning? Why not?"
3. Have them connect the second wire. The motor spins! **Say:** "You made a
   complete circuit: a loop from the battery, through the motor and back."
4. **Ask:** "Which way is the flag spinning?"
5. **Challenge:** "Can you make the motor spin the other way?" Let them work
   it out: swap the two wires.
6. **Hand-off:** "You used your hands to swap the wires. A robot doesn't have
   hands! At the next table, see how a robot swaps them with switches."

**Checkmark when** the student makes the motor spin, then reverses it by
swapping the wires.

**If there's time:** Use the battery tester to check whether a battery is
still good. See [Battery Testing](../activities/battery-test.md). **Ask:** "What
happens to a robot when its battery runs low?"

**Setup tip:** Unclip one wire between students so the batteries don't
drain. Bring spare AA batteries.

## Table 2: Motor Direction

### Station 3: Motor Direction (H-Bridge Simulator)

**Kit:** The [H-Bridge Simulator](../kits/h-bridge-sim/index.md). Print its
one-page [How to Demo](../kits/h-bridge-sim/how-to-demo.html) guide for the
volunteer.

**Big idea:** A robot reverses a motor with four switches arranged like the
letter **H**.

**The engagement:**

1. **Say:** "At the last station you swapped the wires by hand. A robot uses
   four switches instead, arranged like the letter H." Trace the H of lights
   with your finger.
2. **Ask:** "Which two switches do you think will make the motor spin?" Let
   the student try their guess.
3. When they close the **upper left** and **lower right** switches, blue
   lights flow across the H and the motor spins. **Say:** "The lights show
   the path of the current."
4. **Challenge:** "Now make the motor spin the other way." (Upper right and
   lower left: green lights, and the motor reverses.)
5. **Ask:** "What do you think happens if you close both switches on the
   same side?" Let them try. That side turns red: a **short circuit**.
   **Say:** "The current skips the motor and goes straight to ground. In a
   real robot that makes parts very hot. Robot motor chips are designed to
   prevent this."
6. **Hand-off:** "Next, see the real chip that does this job on our robots."

**Checkmark when** the student spins the motor both ways with the switches
and points to the path the current takes.

**If there's time:** **Ask:** "A robot has two wheels. How many switches does
it need?" (Eight: one H for each motor.)

### Station 4: Motor Driver (Spinner Spiral)

**Kit:** The [Spinner Spiral](../kits/spinner-spiral/index.md): a Cytron Maker
Pi RP2040 board, two motors wearing printed
[spiral patterns](../kits/spinner-spiral/spinner-spirals.html), and a USB
battery pack. Print its one-page
[How to Demo](../kits/spinner-spiral/how-to-demo.html) guide.

**Big idea:** One small chip holds two H-bridges, one for each of the
robot's two wheels.

**The engagement:**

1. **Say:** "This is the brain and motor board from the robots in our
   corral." Have the student slide the power switch ON. The green light
   comes on.
2. Point to the black chip between the test buttons. **Say:** "This tiny
   chip holds two H-bridges, like the one you just saw. One for each motor."
3. Have the student press and hold a **Motor 1** test button. **Ask:** "Is
   the spiral shrinking into the center or growing outward?"
4. **Challenge:** "Make Motor 1 spin the other way." (Press the other Motor 1
   button.) Then: "Predict what the Motor 2 buttons will do," and let them
   test it.
5. Have them press a Motor 1 and a Motor 2 button together. **Ask:** "These
   are the robot's two wheels. What happens if one wheel goes forward and
   the other goes backward?" (The robot spins in place.)
6. **Hand-off:** "These buttons run the motors at full speed. Next, see how a
   robot goes slower."

**Checkmark when** the student spins each motor both ways with the test
buttons and says what a robot does when its wheels go opposite ways.

**If there's time:** Point out the tiny red light that comes on with each
button. It shows when the chip is sending power to that motor.

**Setup tip:** Switch the board off between students to save the battery
pack.

## Table 3: Speed and Sensing

### Station 5: Motor Speed (PWM)

**Kit:** The [PWM box](../activities/pwm.md): a power switch, a knob (a
[potentiometer](../activities/pot-lab.md)), a light, and a small display that
shows the pulses. A tablet showing the [PWM MicroSim](../sims/pwm/index.md).
A spare motor, AA battery pack and clip lead for "human PWM." Optional: the
[RPM Lab](https://dmccreary.github.io/stem-robots/kits/rpm-lab/), whose round
display shows the motor's speed like a speedometer. Print the one-page
[How to Demo](../kits/pwm-box/how-to-demo.html) guide for the volunteer.

**Big idea:** A tiny computer controls power by switching it on and off very
fast. Each burst of power is a **pulse**. The wider the pulses, the more "on"
time: a light glows brighter and a motor spins faster. Changing the width of
the pulses is called **pulse-width modulation**, or **PWM**.

**The engagement:**

1. The box starts off. Have the student pick it up and turn on the power
   switch. Then have them turn the knob slowly, all the way each way.
2. **Ask:** "What do you see? Did the light dim when you turned the knob
   down?"
3. **Ask:** "Did the wave on the display change when you turned the knob?
   What part of the wave changes? Does the height change?" Let them look
   closely: the height stays the same. The **width** changes.
4. **Say:** "The shapes that jump up to the top of the display are called
   **pulses**. When the width of the pulses changes, we call it
   **pulse-width modulation**, or **PWM**."
5. Hand over the tablet with the PWM MicroSim. **Ask:** "Can you make this
   screen look like the box?" **Say:** "The duty cycle is how much of the
   time the pulse is on. 50% means on half the time."
6. **Say:** "Wider pulses mean more on-time, so the light looks brighter.
   This turns out to be a very cool way for a microcontroller to tell a motor
   how fast to spin!"
7. **Hand-off:** "You used a knob to tell the computer what you want. A knob
   is a kind of sensor! Next, see sensors that let a robot notice the world
   by itself."

**Checkmark when** the student says, in their own words, that turning the
knob changes the width of the pulses, not their height.

**If there's time:**

- **Human PWM:** Have the student tap a clip lead on and off the spare
  motor's battery pack, quickly. The motor runs, but slower than full speed.
  **Say:** "You just did PWM by hand! The robot's chip does this thousands
  of times every second."
- **For older students:** Have them set the MicroSim slider to 0%, then
  100%. **Ask:** "What does the wave look like?" (A flat line along the
  bottom: always off. A flat line along the top: always on, full speed.)

### Station 6: Sensors

**Kit:** Three distance sensors, each showing its reading: an IR sensor, an
HC-SR04 ultrasonic sensor and a VL53L0X
[time-of-flight](../activities/time-of-flight.md) sensor. For play while
waiting: the
[Tilt-a-Rainbow](https://dmccreary.github.io/moving-rainbow/kits/8x8-matrix-accel/)
and the gyroscope board from the
[Motion Detection Explorer kit](https://dmccreary.github.io/stem-robots/kits/imu-mpu6050/).
See [Sensors](../activities/sensors.md).

**Big idea:** Sensors let a robot measure the world. Distance sensors tell
it how far away the wall is. Motion sensors tell it which way is down and
whether it is spinning.

**The engagement:**

1. **Ask:** "If your eyes were closed, how could you find the wall?" (Reach
   out and touch it, or listen for an echo.) **Say:** "Robots have the same
   choices."
2. **IR sensor:** Have the student move their hand toward it. A light turns
   on when the hand gets close. **Say:** "This one only knows 'something is
   close' or 'nothing is close.'"
3. **Ultrasonic sensor:** **Say:** "This one works like a bat. It sends out a
   sound too high for you to hear and listens for the echo." Have them move
   their hand in and out and watch the number change.
4. **Time-of-flight sensor:** **Say:** "This one times how long a tiny flash
   of invisible laser light takes to bounce back. The robots in the corral
   use this one."
5. **Challenge:** "Hold your hand exactly 10 centimeters from the
   time-of-flight sensor." The student moves their hand until the display
   reads 10 cm.
6. **Hand-off:** "Now the robot knows something about the world. Next, see
   how a robot tells *you* what it knows."

**Checkmark when** the student makes the time-of-flight sensor read 10 cm
and says which sensor works like a bat.

**If there's time:** Tilt the Tilt-a-Rainbow to roll its lights around.
**Say:** "This sensor feels gravity. A robot can use it to know it tipped
over." Or try to fool a sensor: hold a black sleeve in front of the IR
sensor, or a fuzzy sweater in front of the ultrasonic sensor. Older students
and parents can compare all three sensors on the
[Distance Sensor Comparison](https://dmccreary.github.io/stem-robots/posters/distance-sensors/)
poster.

**Setup tip:** This station has the most to see. Let students waiting in
line play with the Tilt-a-Rainbow and the gyroscope board.

## Table 4: Faces and Voices

### Station 7: Displays and Robot Faces

**Kit:** A row of displays, from simplest to fanciest, each with its price on
a folded card: a single LED, a NeoPixel strip, an 8 × 8 LED matrix, a
128 × 64 OLED and a round color smartwatch display. An OLED showing
[robot faces](https://dmccreary.github.io/robot-faces/), with a button that
changes the face. See [Displays](../activities/displays.md).

**Big idea:** A display lets a robot show what it's thinking, from a
one-penny light to a full-color face.

**The engagement:**

1. Point to the single LED. **Ask:** "What can a robot tell you with just one
   light?" (I'm on. My battery is low. I'm busy.)
2. **Ask:** "Which display do you think costs the most? Which costs the
   least?" Then have the student flip the price cards.
3. Show the robot faces. **Say:** "This screen is made of 8,192 tiny dots
   called pixels. The robot turns them on and off to draw a face."
4. **Challenge, mood match:** Describe a situation, and have the student
   press the button until the robot shows the right face:
    - "The robot just found its charger." (happy)
    - "The robot's battery is almost empty." (sleepy)
    - "The robot is about to crash into a wall!" (surprised or afraid)
5. **Hand-off:** "A face is one way a robot can talk to you. Next, see how a
   robot listens and talks with sound."

**Checkmark when** the student matches a face to at least one robot mood and
explains their choice.

**If there's time:** Flip through the watch faces on the round smartwatch
display. **Ask:** "Which part of a face shows feelings best?" Many students
say the mouth. Robot face designers say it's the eyebrows!

**Setup tip:** If your face demo cycles on its own instead of using a
button, have the student say "Stop!" when the right face appears.

### Station 8: Listen and Talk (Microphones and Sound)

**Kit:** A Pico with an INMP441 microphone and an OLED running the
[sound level (VU) meter](https://dmccreary.github.io/fft-benchmarking/labs/08-sound-levels/),
and one running the
[spectrum analyzer](https://dmccreary.github.io/fft-benchmarking/labs/21-real-spectrum/).
A small speaker that plays robot sounds, such as the
[MAX98357A amplifier kit](https://dmccreary.github.io/stem-robots/kits/max98357a-amp/).

**Big idea:** A microphone turns sound into numbers. A robot uses those
numbers to tell how loud a sound is, and whether it is high or low.

**The engagement:**

1. **VU meter:** **Ask:** "Say 'robot' in a whisper, then in your normal
   voice." Watch the bar jump. **Say:** "The microphone measures the sound
   thousands of times every second."
2. **Spectrum analyzer:** **Say:** "This screen splits a sound into low
   notes and high notes, like a piano keyboard. Low notes are on the left,
   high notes are on the right."
3. **Challenge:** "Whistle or hum, starting low and sliding up high. Can you
   move the tallest bar from the left side to the right side?"
4. **Talk back:** Play a robot sound on the speaker. **Say:** "A speaker is
   like a microphone working backwards. It turns numbers back into sound.
   That's how robots beep and talk."
5. **Hand-off:** "Next, see a gadget that puts a screen, a microphone and a
   speaker together."

**Checkmark when** the student moves the spectrum's peak from low to high
with their voice and says which side shows the high notes.

**If there's time:** Clap once in front of the spectrum analyzer. **Ask:**
"Why did almost every bar jump?" (A clap is lots of notes at once.)

**Setup tip:** A busy room is loud, so the VU meter may stay high all the
time. The whistle challenge still works, because the tallest bar follows
the loudest note. Hold the microphone close to the student.

## Table 5: Putting It All Together

### Station 9: Study Buddy

**Kit:** The
[Study Buddy base kit](https://dmccreary.github.io/open-study-buddy/kits/study-buddy-base/intro/)
from the [Open Study Buddy](https://dmccreary.github.io/open-study-buddy/)
book: a Pico 2 W with a 2.1-inch round color display, a microphone, a speaker
and three buttons (MODE, UP and DOWN). It runs the kit's finished demo as
`main.py`. Optional: sticky notes, markers and a poster titled "My Study
Buddy would…"

**Big idea:** The parts you just saw, a screen, a microphone, a speaker and a
tiny computer, can make a helpful gadget too. A Study Buddy is like a robot
without wheels.

**How the demo works:** At power-up it shows a slide show of twelve screens,
one for each thing the Study Buddy can do. **Hold any button for one second**
to try the demo on the screen. Inside a demo, hold **UP** for the next demo,
hold **DOWN** for the one before, or hold **MODE** to go back to the slide
show. The recorder is demo 8, and the Spanish quiz is demo 10.

**The engagement:**

1. **Ask:** "This gadget uses parts from the last two stations. Can you find
   its face, its ears and its mouth?" (Display, microphone, speaker.) Then:
   "Where is its brain?" (The Pico.)
2. Open the **Record and Play Back** demo. **Challenge:** "Press UP, then say
   something for three seconds." The Study Buddy plays it right back. Press
   DOWN to hear it again.
3. **Ask:** "Which part heard you? Which part talked back?" **Say:** "The
   microphone turned your voice into numbers, the Pico saved them, and the
   speaker turned the numbers back into your voice."
4. **Ask:** "This Study Buddy only listens when you press the button. Should
   a gadget always be listening, or only when you ask it to?" Let the student
   explain their answer. **Say:** "Good engineers think about privacy too."
5. **Hand-off:** "A Study Buddy has a face, ears and a voice, but no wheels.
   Last stop: a robot that follows rules to drive by itself."

**Checkmark when** the student records their voice, plays it back, and says
which part heard them (the microphone) and which part talked back (the
speaker).

**If there's time:**

- Try the **Spanish Quiz**. The speaker says a Spanish word, and the student
  picks its meaning: UP and DOWN move the highlight, and a short press of
  MODE chooses. **Say:** "A Study Buddy can help you study, too."
- Have the student write or draw what they'd want a Study Buddy to do on a
  sticky note, and add it to the poster.
- The round screen has 360 × 360 = 129,600 pixels. That's almost 16 times as
  many as the robot-face screen at Station 7.

**Setup tips:**

- The demo needs no WiFi. Only the weather forecast on the clock screen
  uses it.
- Test the Spanish quiz the night before. If it shows the words instead of
  saying them, the `spanish/` folder of sound files is missing. The kit's
  `upload-code.sh` copies it to the Pico.
- In a loud room, hold the Study Buddy close to the student's ear for the
  playback.
- If you use the poster, take a photo of it at the end of the day. It's a
  list of what students want to build next.

### Station 10: Robot Rules (Collision Avoidance)

**Kit:** A collision avoidance robot with a time-of-flight sensor, such as
the [Base Bot](https://dmccreary.github.io/stem-robots/kits/base-bot/20-collision-avoidance-robot/),
set on a stand so its wheels spin in the air. Optional: an
[Adjusta Bot](https://dmccreary.github.io/stem-robots/kits/adjusta-bot/),
whose knobs change its speed, turn distance and turn time. The rule card
below, printed large. It's on the second-to-last page of the
[station signs](signs.html).

```text linenums="0"
REPEAT FOREVER:
    IF something is closer than 20 cm:
        back up
        turn left or right
    OTHERWISE:
        go forward
```

**Big idea:** A robot that drives itself follows simple rules. Our robots
follow just one.

**The engagement:**

1. **Say:** "Here is the robot's whole program, in plain words." Read the
   rule card together.
2. **Ask:** "Which parts of the robot follow this rule?" (The sensor sees,
   the brain decides and the motors move.) Point to each part. The student
   has seen all of them today.
3. Have the student hold their hand far from the sensor. The wheels spin
   forward. **Ask:** "What do you think will happen when your hand gets
   close?" Then have them move it in. The wheels reverse, then turn.
4. **Challenge:** "Tell me the robot's rule in your own words."
5. **Ask:** "What if the robot waited until it was really close to turn?"
   (It would crash.) "What if it turned when things were still far away?"
   (It would turn all the time and never get anywhere.) With an Adjusta Bot,
   let the student turn the distance knob and test their guess.
6. **Hand-off:** "Now go watch the robots in the corral follow this rule all
   by themselves!"

**Checkmark when** the student makes the robot turn with their hand and says
the rule in their own words.

**If there's time:** **Ask:** "Our robot picks left or right at random. Why
not always turn right?" (It could get stuck going around and around in a
corner.) Older students can try the
[Collision Avoidance Arena MicroSim](https://dmccreary.github.io/stem-robots/sims/collision-avoidance-arena/)
on a tablet.

**Setup tip:** Keep this robot on its stand, or hold it up. A robot set down
on the table will drive right off the edge.

## The Robot Corral

The corral doesn't have a checkmark. It's the reward: students watch robots
use every station's idea at once.

- **One volunteer keeps the corral.** They start and stop robots, rescue
  stuck ones and swap batteries.
- **Look, then ask.** Students can watch, add a cardboard block for the
  robots to steer around, and predict which way a robot will turn. Ask
  students to check with the corral keeper before picking up a robot.
- **Count and wonder.** **Ask:** "How many times does this robot turn in 30
  seconds?" "Does a robot ever get stuck? Why?"
- **No races.** Ask which robot is the best explorer, not the fastest. See
  [Exploration not Competition](../exploration-not-competition.md).
- **Turn robots off when they're not running** to save their batteries.

## Badges and Goodbye

![Round Robot Expert badge. A blue ring says The Thinking Spot across the top and Robot Expert across the bottom, with a gold star on each side. A smiling cartoon robot car sits in the middle.](../img/robot-expert-badge.png){ width="240" align="right" }

Students who finish every station earn the round **Robot Expert** badge.
Download the [PNG](../img/robot-expert-badge.png) for printing on round
sticker labels, or the [SVG](../img/robot-expert-badge.svg), which stays
sharp at any size. To change the words or colors, edit the settings at the
top of `src/badge/make_robot_expert_badge.py` and run it again.

Students bring their checklists back to Table 1.

1. **Say:** "Can I see your checklist? Wow, you finished every station!
   Congratulations!"
2. Let the student pick any badge color from the badge box.
3. **Ask the student:** "What was your favorite station?" Make a tally mark
   under that station's number on the tally sheet. At the end of the day
   you'll know which stations students liked best.
4. **Ask parents:** "Do you have any questions about how kids can learn more
   about robots and STEM?" See [Assessment](../process.md#assessment) for the
   Code Savvy link.

Younger students get tired. If a student finishes most of the stations and
needs to leave, we suggest giving them a badge anyway.

## Pacing and Volunteers

- Ten stations at three to five minutes each take a student about 30 to 45
  minutes, plus time at the corral.
- The best staffing is one volunteer per station, plus a greeter and a corral
  keeper: twelve people.
- With fewer people, one volunteer can run both stations on a table. Each
  table's two stations share one topic, so this works well. A greeter, five
  table volunteers and a corral keeper make seven people.

## The Student Checklist

Each student gets a quarter-sheet "Robot Expert Badge" checklist. It lists
all ten stations, each with a box and a short reminder of the challenge. The
volunteer at Table 1 checks off Station 1.

[Print the student checklist](checklist.html){ .md-button .md-button--primary }
[Print the station signs](signs.html){ .md-button }

Each checklist sheet cuts into four checklists, so print 25 sheets for 100
students. The station signs print on seven sheets:

- Sheets 1 to 5 are the station signs, one sheet per table. Cut each sheet in
  half and tape each sign to the front edge of its station.
- Sheet 6 is the robot's rule card, twice: one for Station 10 and one for the
  Robot Corral.
- Sheet 7 is the Table 1 tally sheet.

In your browser's print dialog, set **Margins** to **None** so the cut lines
land in the middle of the page.

## The Night Before

- Charge every USB battery pack and robot battery. See
  [Maintaining Battery Packs](../appendices/maintaining-battery-packs.md).
- Put fresh AA batteries in the Station 2 and Station 5 battery packs, and
  pack spares.
- Print the [student checklists](checklist.html), the
  [station signs](signs.html) (with the rule cards and the tally sheet), and
  the four How to Demo guides for Stations 2, 3, 4 and 5.
- Pack pencils, the badge box, sticky notes, markers, the "My Study Buddy
  would…" poster and painter's tape.
- Load the PWM MicroSim on a tablet for Station 5.
- Fold up the cardboard corral fence and pack a few cardboard blocks for
  obstacles.
- Test every kit once: turn it on, run its demo and turn it off.
