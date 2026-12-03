# Lab 2: Hardware Probe

A **probe** is a test program. It does not make a light show. It checks
every part of your kit — both strips and both buttons — and prints a
report that ends with `TEST PASS` or `TEST FAIL`.

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Before we build any light shows, let's check that every part is awake.
    Every bug is just a puzzle in disguise, and this program finds the
    puzzles for us!

**Program file:** [`02-probe.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/two-rows/02-probe.py)

## What You'll Learn

- What a probe program is and why it saves time
- How to read `TEST PASS` and `TEST FAIL`
- What a pin level of 1 or 0 means
- Why this kit has **two** separate ground rails

## What You'll Need

- Your kit wired as shown on the [kit page](index.md#how-the-parts-connect)
- `config.py` saved on the Pico
- Thonny open on your computer

## The Program

This program checks `config.py`, both button pins and both strip data
pins, lights three test pixels in each row, then waits for you to press
both buttons.

```python
--8<-- "src/kits/two-rows/02-probe.py"
```

In **each** row, pixel 0 should light red, the middle pixel green, and the
last pixel blue. Press each button when the report asks, and its row
flashes orange to say thank you.

The end of a good report looks like this:

```text
Button press check
==================================================
Press each button once (you have 10 seconds)...
Button 1 press seen after 1.4 seconds.
Button 2 press seen after 2.1 seconds.

TEST PASS - config.py, the buttons and the data pins look right
```

## How It Works

The probe turns on the Pico's **pull-up resistor** for every pin. A
pull-up holds a pin at 1 when nothing is touching it. If a pin reads 0
when nobody is pressing anything, a wire is touching ground by mistake.

This kit has two ground rails on the breadboard: one for the pixels and
one for the buttons. The probe cannot tell which rail is missing a wire —
only that the pixels or the buttons are not responding. If the buttons
work but a row stays dark, check that the **top** ground rail reaches the
Pico's `GND`.

The probe cannot see the strips. You are its eyes! Check that the red,
green and blue pixels really light up in both rows.

## Try It Yourself

1. Change `BRIGHTNESS` in `config.py` to `0.5` and run the probe again.
   What changes?
2. Disconnect one row's data wire and run the probe. Which line in the
   report changes?

## Check Your Understanding

1. What does a pull-up resistor do?
2. Why does this kit need two separate ground rails?
3. If a row stays dark but its button still prints a message, what is the
   first thing to check?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrating">
    You did it! Both rows and both buttons just proved they're ready to go.

## What's Next

Go on to [Lab 3: Test the Buttons](03-test-buttons.md).
