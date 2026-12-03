# Lab 2: Hardware Probe

A **probe** is a test program. It does not make a light show. It checks
every part of your kit — the strip, both knobs, and both knobs' buttons —
and prints a report that ends with `TEST PASS` or `TEST FAIL`.

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Before we start spinning knobs, let's check that every part is awake.
    Every bug is just a puzzle in disguise, and this program finds the
    puzzles for us!

**Program file:** [`02-probe.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/two-knobs-and-button/02-probe.py)

## What You'll Learn

- What a probe program is and why it saves time
- How to read `TEST PASS` and `TEST FAIL`
- What a pin level of 1 or 0 means
- How to tell the probe found a real press or turn, not just noise

## What You'll Need

- Your kit wired as shown on the [kit page](index.md#how-the-parts-connect)
- `config.py` saved on the Pico
- Thonny open on your computer

## The Program

This program checks `config.py` and every pin's idle level, lights three
test pixels on the strip, then waits up to 15 seconds for you to press and
turn each knob.

```python
--8<-- "src/kits/two-knobs-and-button/02-probe.py"
```

Pixel 0 should light red, the middle pixel green, and the last pixel
blue. For **each** knob: press it in once, and give it one turn in either
direction. A matching pixel flashes orange each time the probe sees your
press or turn.

The end of a good report looks like this:

```text
Knob button and rotation check
==================================================
For EACH knob: press it in once, and give it one turn in either
direction. You have 15 seconds.
Knob 1 turn seen (CCW) after 0.9 seconds.
Knob 2 turn seen (CCW) after 2.8 seconds.
Knob 2 button press seen after 4.5 seconds.
Knob 1 button press seen after 5.7 seconds.

TEST PASS - config.py, both knobs and the strip look right
```

## How It Works

The probe turns on the Pico's **pull-up resistor** for every pin. A
pull-up holds a pin at 1 when nothing is touching it. If a pin reads 0
when nobody is pressing or turning anything, a wire is touching ground by
mistake.

To spot a turn, the probe watches a knob's **A** pin for the moment it
drops from 1 to 0, then checks the **B** pin to see which way you turned —
this is the same trick you'll build yourself in
[Lab 3](03-rotary-color.md).

## Try It Yourself

1. Change `BRIGHTNESS` in `config.py` to `0.5` and run the probe again.
   What changes?
2. Only turn Knob 1, and let the 15-second timer run out without touching
   Knob 2. What does the report say about Knob 2?

## Check Your Understanding

1. What does a pull-up resistor do?
2. What two things does the probe wait for on each knob?
3. If a knob's turns are never seen, which two wires would you check
   first?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrating">
    You did it! Both knobs and the strip just proved they're ready to go.

## What's Next

Go on to [Lab 3: Rotary Color](03-rotary-color.md).
