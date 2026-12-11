# Study Buddy

!!! tip "Showing the kit to students?"
    Print the one-page guide
    [How to Demo the Study Buddy](how-to-demo.html). It walks you through
    setup and a five-minute, hands-on demo, and fits on one 8.5 × 11 sheet.

![The Study Buddy: a round color screen on a clear stand listing its parts, with a microphone at the bottom of the screen, a purple amplifier board, and a Pico on a breadboard behind](study-buddy-front.jpg){ width="400" }

The Study Buddy at Station 9 is the
[Study Buddy base kit](https://dmccreary.github.io/open-study-buddy/kits/study-buddy-base/intro/)
from the [Open Study Buddy](https://dmccreary.github.io/open-study-buddy/)
book. It puts the parts from Stations 7 and 8 together into one gadget:

| Part | What it does |
|---|---|
| Raspberry Pi Pico 2 W | The brain |
| 2.1-inch round color display (360 × 360) | The face |
| INMP441 microphone | The ears |
| MAX98357A amplifier and speaker | The mouth |
| Three buttons: MODE, UP and DOWN | Let you control it |

![The Study Buddy from the side: the Pico, three small buttons, a black speaker and a purple amplifier board on a clear base](study-buddy-side.jpg){ width="400" }

## The Demo

The kit runs its finished demo as `main.py`. At power-up it shows a slide
show of twelve screens, one for each thing the Study Buddy can do.

- Press UP or MODE to skip ahead in the slide show, or DOWN to go back.
- Hold any button for one second to open the demo on the screen.
- Inside a demo, hold UP for one second for the next demo, DOWN for the one
  before, or MODE to go back to the slide show.

At Robot Day we use **Record & Play** (demo 8): tap UP, talk for three
seconds, and hear it played back. Tap DOWN to hear it again. The
**Spanish Quiz** (demo 10) is a good extra for students who finish early.

The demo needs no WiFi. Only the weather forecast on the clock screen
uses it.
