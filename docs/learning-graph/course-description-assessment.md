---
title: Course Description Assessment
description: Quality assessment of the Robot Day course description for generating a learning graph
quality_score: 34
---

# Course Description Assessment

**Assessed:** 2026-12-12
**Source:** [Robot Day Course Description](../course-description.md)
**Skill:** learning-graph-generator v1.07

## Summary

The [course description](../course-description.md) is a clear, practical
outline of the Robot Day event. It walks through each table and the
Robot Corral. However, it is written as an event plan, not a course
description. It has no prerequisites, no topics excluded and no
"After this course students will be able to..." outcomes organized by
Bloom's Taxonomy. On its own it would support only about 120 to 150
concepts.

**Overall quality score: 34 / 100**

Because the course description alone is too thin for a 400-concept
learning graph, the concept list was built from **all 87 markdown files
in this site** (about 51,000 words). These include the activity pages,
kit lessons, station guide, prompts, lesson plans and appendices.
The full site holds far more material than the course description
suggests.

## Scoring Rubric

| Element | Points | Score | Notes |
|---|---|---|---|
| Title | 5 | 4 | "Robot Day Course Description" is clear but names the event, not a course. |
| Target Audience | 5 | 5 | Students in grades 4 to 9 who are curious about how robots work. |
| Prerequisites | 5 | 0 | Not stated. Should say "None" if none are required. |
| Main Topics Covered | 10 | 9 | Seven tables plus the Robot Corral, each with clear subtopics. |
| Topics Excluded | 5 | 0 | Not stated. |
| Learning Outcomes Header | 5 | 0 | No "After this course, students will be able to..." statement. |
| Remember Level | 10 | 2 | Only implied by questions such as "What are dead batteries?" |
| Understand Level | 10 | 3 | Implied by "Why do robots need batteries?" and "How does a robot avoid crashing into a wall?" |
| Apply Level | 10 | 3 | "Create a motor circuit" and "Adjusting the settings in your robot." |
| Analyze Level | 10 | 2 | Only "Display tradeoffs - cost and quality." |
| Evaluate Level | 10 | 0 | No outcomes that ask students to judge or compare. |
| Create Level | 10 | 1 | Turning rules are mentioned, but there is no creation outcome or capstone. |
| Descriptive Context | 5 | 5 | Good description of the event flow, room setup and $19 robot. |
| **Total** | **100** | **34** | |

## Content Found

The course description covers:

- **Welcome table:** checklist and the Robot Expert sticker challenge
- **Batteries:** types, polarity, dead batteries, testing, recharging, why robots need batteries
- **Motors:** motor circuits, red and black wires, completing a circuit, reversing direction
- **Controlling motors:** reversing switch, H-bridge simulator, speed control, power knob, PWM
- **Sensors:** buttons, knobs, time-of-flight, ultrasonic, compass, accelerometer
- **Displays:** LEDs, RGB LEDs, LED strips, character and graphic displays, OLED, smartwatch displays, tradeoffs
- **Microcontrollers:** what a microcontroller is, program rules, collision avoidance robot
- **Robot Corral:** robots avoiding walls and hands

## Content in the Site That the Course Description Is Missing

The rest of the site goes well beyond the course description:

- **The ten-station layout** in the [Stations guide](../stations/index.md), which replaced the seven-table layout
- **New kits:** Spinner Spiral, Compass Kits, Tilt-a-Rainbow, Displays and Robot Faces, Listen and Talk, Study Buddy and Robot Rules
- **Sound and audio:** microphones, sound level meters, spectrum analyzers, speakers and voice privacy
- **MicroPython programming:** the H-Bridge Simulator lessons teach loops, lists, functions, modulo, `try`/`finally`, pull-up resistors and debouncing
- **Motor drivers:** the MX1508 dual H-bridge chip, its truth table, brake and coast
- **Battery maintenance:** corrosion, cleaning and load testing battery packs
- **Event design:** greeter, check-in, tally sheet, volunteers, room layout, scaling and budgets
- **Pedagogy:** exploration over competition, inclusion, growth mindset and AI-generated lesson plans
- **AI and machine learning:** Donkey Car, computer vision and the AI Racing League

## Estimated Concept Count

| Source | Estimated concepts |
|---|---|
| Course description alone | 120 to 150 |
| Full site (all markdown files) | 450 to 550 |
| Concepts selected for this learning graph | 400 |

Similar one-day STEM outreach programs usually support 100 to 200
concepts. This site supports many more because it also serves as a
guide for organizers, volunteers and teachers who follow up with
MicroPython coding labs.

## Strengths

- A clear audience (grades 4 to 9) and a concrete, low-cost robot ($19)
- A logical order that builds from power to motion to sensing to control
- Every table is hands-on, with something students can touch and change
- The Robot Corral gives the event a strong finish

## Gaps

1. **No learning outcomes.** Add an "After Robot Day, students will be able to..." section.
2. **No prerequisites.** State "None" if no prior knowledge is needed.
3. **No topics excluded.** For example: soldering, building a robot from scratch and competitive robotics.
4. **Out of date.** The table list does not match the ten stations in the [Stations guide](../stations/index.md).
5. **No organizer outcomes.** Much of the site teaches adults how to run the event.

## Suggested Bloom's Taxonomy Outcomes

After Robot Day, students will be able to:

- **Remember:** name the main parts of a robot (power, motors, sensors, brain, displays, rules) and identify the positive and negative ends of a battery.
- **Understand:** explain why a motor needs a complete circuit and why reversing the current reverses the motor.
- **Apply:** build a motor circuit with alligator clips and reverse the motor by swapping the wires.
- **Analyze:** compare infrared, ultrasonic and time-of-flight distance sensors by range, speed and cost.
- **Evaluate:** judge which display or sensor is best for a $19 robot and defend the choice.
- **Create:** state a robot's collision avoidance rule in their own words and propose a new distance or turn setting.

## Recommendation

The score is below the recommended threshold of 70. Improving the course
description with the outcomes above, a prerequisites line, a topics excluded
list and the ten-station layout would raise it above 85. Because this
learning graph was built from the full site rather than the course
description alone, the 400 concepts still cover the whole program.
