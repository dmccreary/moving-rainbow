# Lab 2: Hardware Probe

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Before we scare anyone, let's make sure every wire is where it should be!
    This lab is a detective that checks your whole kit and reports back.
    Let's light this up!

**Program file:** [`02-probe.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/02-probe.py)

## What you'll learn

- How a program can check its own settings before it trusts them
- How a microcontroller's **internal pull-up resistor** makes a loose wire
  show up as a problem instead of hiding it
- How to read `TEST PASS` and `TEST FAIL` output and act on it
- How to estimate the **current** (in milliamps) a strip of pixels will draw

## What you'll need

- Your Pico wired to the 60-pixel strip and the button, as shown in the
  [kit's wiring diagram](index.md#how-the-parts-connect)
- `config.py` saved onto the Pico (see [Get the Code onto the Pico](index.md#get-the-code-onto-the-pico))
- Thonny open and connected to your Pico, or a terminal with `./run-probe.sh`

## The program

This program checks `config.py`, checks your wiring, lights three test
pixels, waits for a button press, and finishes with one clear verdict:
`TEST PASS` or `TEST FAIL`.

```python title="02-probe.py"
--8<-- "src/kits/halloween-60-button/02-probe.py"
```

Run it and watch both the **Shell** in Thonny and the strip itself. You
should see pixel 0 turn **red**, the middle pixel turn **green**, and the
last pixel turn **blue**. Press the button when the Shell asks you to.

## How it works

### A list that collects problems as it goes

```python title="02-probe.py (line 43)"
--8<-- "src/kits/halloween-60-button/02-probe.py:43:43"
```

`problems` starts out empty. Every check in this program can `append` a short
message to it if something looks wrong. At the very end, the program looks at
whether `problems` is still empty to decide between `TEST PASS` and
`TEST FAIL`. This is a common pattern: collect everything that's wrong
instead of stopping at the first one, so you can fix every problem in one trip
instead of one at a time.

### Checking config.py makes sense

```python title="02-probe.py (lines 71-80)"
--8<-- "src/kits/halloween-60-button/02-probe.py:71:80"
```

The probe doesn't just print your settings — it checks them. If
`BRIGHTNESS` is outside a safe range, it adds a problem to the list. It also
does some math: `NUMBER_PIXELS * 3 * MILLIAMPS_PER_CHANNEL * BRIGHTNESS`
estimates the **worst-case current** your strip could draw, in milliamps
(mA). Each pixel has 3 tiny LEDs inside (red, green, and blue), and each one
can draw about 20 mA at full brightness.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    60 pixels times 3 colors times 20 mA is 3,600 mA at full brightness —
    way more than a USB battery pack wants to supply. Multiplying by
    `BRIGHTNESS` (0.25 by default) brings the worst case down to a much
    safer 900 mA. That one line of math is why `config.py` keeps
    `BRIGHTNESS` low.

### Pull-ups turn a loose wire into a loud problem

```python title="02-probe.py (lines 86-100)"
--8<-- "src/kits/halloween-60-button/02-probe.py:86:100"
```

`Pin.PULL_UP` turns on a resistor *inside* the chip that gently holds a pin at
3.3 volts (reading as `1`) until something pulls it down to `0`. Before you've
touched anything, the button pin should read `1` and the strip's data pin
should read `1`. If either one reads `0` already, something is wired to
ground (`GND`) by mistake — a short, a loose wire, or a wire in the wrong
hole. Catching this *before* lighting the strip saves you from guessing later.

### Three pixels you can check with your eyes

```python title="02-probe.py (lines 106-115)"
--8<-- "src/kits/halloween-60-button/02-probe.py:106:115"
```

Pixel 0 is the very start of the strip (closest to **DIN**). Pixel
`NUMBER_PIXELS - 1` is the very end. Lighting the first, middle, and last
pixels in three different colors tells you a lot at once: if all three light
up, your whole strip is connected end to end. If only the first part lights,
you've found a broken connection partway down.

### Waiting for a press, without waiting forever

```python title="02-probe.py (lines 121-137)"
--8<-- "src/kits/halloween-60-button/02-probe.py:121:137"
```

`ticks_ms()` reads the Pico's internal clock in milliseconds.
`ticks_diff(ticks_ms(), start)` tells you how much time has passed since
`start`. The `while` loop keeps checking the button, ten milliseconds at a
time, until either you press it or 10 seconds go by. This way the probe
doesn't freeze forever waiting for a press that might never come — it reports
`no button press was seen` and moves on.

## Try it yourself

1. Unplug the button wire from **GND** for a moment (with the Pico
   unpowered), then run the probe again. What does it report now?
2. In `config.py`, change `BRIGHTNESS` to `0.5` and run the probe. Does the
   worst-case current estimate change the way you'd expect?
3. Change `BRIGHTNESS` back to `0.25` before moving on to the next lab.

## Check your understanding

1. Why does the probe collect problems in a list instead of stopping at the
   first one it finds?
2. What does the internal pull-up resistor do to a pin that isn't connected
   to anything?
3. Why does lighting the first, middle, and last pixel tell you more than
   lighting just the first one?
4. What does `ticks_diff(ticks_ms(), start)` measure?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    You've checked every wire in the kit with code instead of guesswork. Now
    you can trust what you build on top of it.

**What's next:** In [Lab 3: Blink the First Pixel](03-blink-first-pixel.md),
you'll light up the strip for the very first time.
