# Maintaining Battery Packs

Most Robot Day robots run on four AA batteries in a plastic
battery pack, such as the black 4×AA holders that come with the
[2WD robot car chassis kits](../parts.md). Between annual events the
robots sit in storage bins. When you open the bins a year later you
will often find dead batteries and a white or blue-green crust on the
battery contacts. Even after you put in fresh batteries, the corroded
contacts no longer make a good connection, so the robot stalls,
resets, or runs slowly.

This appendix covers what that crust is, how to clean a battery pack,
when to replace a pack instead, how to test every pack before the
event, and how to keep the problem from coming back.

## What Leaks Out of an Alkaline Battery

Standard alkaline AA batteries, such as Duracell Coppertop and
Energizer Max, do not leak acid. They leak **potassium hydroxide**,
which is a strong base. When it reacts with carbon dioxide in the air
it forms the white crystals of **potassium carbonate** that you see on
the contacts.

That chemistry decides what you clean it with:

- **Use a mild acid,** such as white vinegar or lemon juice. It
  neutralizes the residue and dissolves the crust. Fizzing means it
  is working.
- **Don't use baking soda.** Baking soda is the right choice for
  lead-acid car batteries, which leak acid. On alkaline leaks it does
  nothing useful.
- **Use contact cleaner last.** Most contact cleaner sprays are
  solvents. They remove oil and light oxidation, but they won't
  neutralize or dissolve the crust.

The date printed on a battery tells you how long it holds its charge
in storage. It is not a promise that the battery won't leak.
Batteries that are partly used and then left in a device for a year
are the ones most likely to leak.

!!! Warning
    Potassium hydroxide is caustic, and the dry crystals flake off
    when you brush them. Wear gloves and safety glasses, and work
    outside or over a trash can. This is a job for adults, not
    students. Throw away any battery that has leaked, following your
    local disposal rules. Only the battery packs are worth cleaning.

## Supplies

- Nitrile gloves and safety glasses
- An old toothbrush and cotton swabs
- White vinegar
- 91–99% isopropyl alcohol
- A fiberglass scratch-brush pen (or a pencil eraser, or 400–600 grit
  sandpaper)
- Contact cleaner spray
- Optional: **DeoxIT D5** (a cleaner) or **DeoxIT Gold** (a protectant)
  from CAIG Labs
- A multimeter and one set of four fresh AA batteries used only for
  testing
- Optional: a 10 Ω, 5 W resistor for load testing
- A paint pen for marking packs that pass
- A few spare 4×AA holders (about $1–2 each) for packs that can't be
  saved

## Where a Battery Pack Fails

Current has to pass through 8 contacts and 3 internal metal straps,
plus the wires and any switch, before it reaches the robot. Check each
of these:

1. **Springs (negative ends).** These are nickel-plated steel. Once
   the plating is gone they turn orange with rust. Cleaning won't fix
   a rusty spring, so replace that pack.
2. **Flat tabs (positive ends).** These are usually brass or nickel,
   and they clean up well.
3. **Series straps.** These metal strips connect one battery to the
   next and fold through slots to the back of the holder. This is the
   hidden problem: corrosion gets trapped between the strap and the
   plastic, so the front of the pack looks clean but the connection
   still cuts in and out. Turn every pack over and look at the back.
4. **Solder joints and leads.** The potassium hydroxide creeps up
   under the wire insulation. If the copper is black or green, or the
   wire is stiff near the solder joint, re-solder it or replace the
   pack.
5. **The switch,** if the pack has one.
6. **The connector** at the end of the leads (JST, Dupont, or barrel
   plug). It can corrode too.

## Sort the Packs First

With a bin full of robots, sort every pack into one of three piles
before you start cleaning. This keeps you from spending ten minutes
on a pack that should have gone in the trash.

| Condition | Treatment | Time |
|---|---|---|
| Light white powder only | Dry brush → isopropyl → contact cleaner | ~2 min |
| Crust, but the metal is solid | The full cleaning process below | ~10 min |
| Rusty springs, green wires, corroded straps, cracked plastic, or a switch that's still flaky after cleaning | **Replace the pack** | — |

## Cleaning Process

1. **Brush off the loose crust while it's dry.** An old toothbrush
   works well.
2. **Dab vinegar on each contact, spring, and visible strap** with a
   cotton swab. Let it sit for a minute, then scrub. Use only a
   little so it doesn't soak into the holder or wick down the wires.
3. **Wipe everything with isopropyl alcohol.** This removes the
   vinegar and water and dries quickly.
4. **Scrub stubborn oxidation off the metal** with the fiberglass
   pen, eraser, or sandpaper. Scrubbing can wear off the nickel
   plating, which is why the next step matters.
5. **Spray the contacts with contact cleaner.** For better results,
   finish with DeoxIT D5 or DeoxIT Gold. Both leave a thin film that
   slows corrosion from coming back.
6. **Clean the switch and connector.** Spray contact cleaner into the
   switch and flip it 20–30 times. Clean the connector the same way.
7. **Check the wires.** If the copper is black or green, cut the wire
   back to bright copper and re-solder it, or replace the pack.

!!! Tip "Don't soak the whole pack"
    Apply vinegar with a swab only. If you dunk the whole pack, liquid
    gets trapped behind the series straps and keeps corroding them. If
    a pack does get soaked, let it dry overnight or use a hair dryer
    on low.

## Test Each Pack Before the Event

Use your set of four fresh test batteries for every pack, so you're
testing the pack and not the batteries.

1. **Open-circuit check.** With nothing connected, the voltage across
   the leads should be about 6.2–6.4 V. A reading of zero, or far
   below that, means a contact isn't touching at all.
2. **Wiggle test.** Keep the meter on the leads, then twist each
   battery and flex the wires. If the reading flickers, there's a bad
   contact or a broken wire.
3. **Load test.** This is the test that catches hidden strap
   corrosion. Run the robot's motors, or connect the 10 Ω, 5 W
   resistor for a few seconds (it gets hot). Compare the voltage at
   the leads with the sum of the four battery voltages measured
   directly on the batteries. If they differ by more than about
   0.2 V, a contact is bad. To find it, measure across each contact
   point one at a time.

Mark each pack that passes with a paint-pen dot and the year. Next
year you'll know which packs were already checked.

See [Battery Testing](../activities/battery-test.md) for a student
activity on testing the batteries themselves.

## Preventing Corrosion

Some fixes, roughly from most to least effective:

1. **Take the batteries out at the end of every event.** Put them in
   a zip bag in the same bin so they stay with the robot but don't
   touch the contacts. This one change prevents most of the damage.
2. **Switch to lithium AA batteries** (such as Energizer Ultimate
   Lithium). They basically don't leak, last about 20 years in
   storage, and are lighter. They cost more, and fresh cells read
   about 1.8 V each, so a 4-pack can reach about 7.2 V. Check that
   your robots' regulator or motor driver can handle that.
3. **Switch to low-self-discharge NiMH rechargeable batteries**
   (Eneloop or similar), and charge them the week before the event.
   They rarely leak. A 4-pack gives only 4.8 V, though, so motors
   will run slower if the robots were designed for 6 V. See
   [Battery Recharging](../activities/battery-recharging.md) for
   charging safety.
4. **Store the bins somewhere with steady temperature and humidity.**
   A garage or attic with big temperature swings causes condensation,
   which speeds up corrosion. A few silica gel packs in each bin also
   help.

For an annual event, taking the batteries out after every event and
using NiMH batteries that you charge the week before is probably the
cheapest approach that holds up over time.
