# Lab 1: Blink the Onboard LED

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Every spooky light show starts with one little blink! I'm an LED (a
    light-emitting diode) too, so this one is close to my heart. Let's light
    this up!

**Program file:** [`01-blink-onboard-led.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/01-blink-onboard-led.py)

## What you'll learn

- How a Python program loads tools with `import`
- How a **variable** (a name stuck on a value) makes code easier to change
- How to turn a pin on and off to blink the LED
- How `while True` repeats code forever
- How the `sleep` time sets the speed

## What you'll need

- Your Raspberry Pi Pico and a USB data cable
- Thonny open and connected to your Pico
- No wires and no `config.py` for this lab. This program uses the small LED
  that is already built onto the Pico board

## The program

This program blinks the Pico's own LED over and over. It checks that your
Pico is connected to Thonny and running MicroPython, before you wire up
anything else.

```python title="01-blink-onboard-led.py"
--8<-- "src/kits/halloween-60-button/01-blink-onboard-led.py"
```

Open the file in Thonny and click the green **Run** button. The small LED
near the USB connector blinks on and off, four times every second.

Click the red **Stop** button when you want it to end.

## How it works

### Give your numbers names

```python
BUILT_IN_LED_PIN = 25    # every Pico has an LED wired to this pin
BLINK_DELAY = 0.25       # seconds the LED stays on or off - change me!
```

A **variable** is a name stuck on a value. `BUILT_IN_LED_PIN` is a name for
the number 25 — the pin the Pico's own LED is wired to. `BLINK_DELAY` is a
name for `0.25`, a number with a decimal point. Names written in capital
letters are a habit programmers use for settings that don't change while the
program runs. When you want a slower blink, you change one number at the top
and nothing else.

### Make the LED object

```python
led = Pin(BUILT_IN_LED_PIN, Pin.OUT)
```

This line creates a `Pin` that controls pin 25. `Pin.OUT` means the pin sends
a signal *out*, so it can turn a light on. The result is kept in a variable
named `led`.

### Repeat forever

```python
while True:
    led.toggle()          # switch the LED on if it's off, or off if it's on
    sleep(BLINK_DELAY)
```

The `while True:` line starts a **loop**, which is code that repeats. Because
`True` is always true, this loop never ends. `led.toggle()` flips the LED —
on becomes off, and off becomes on. Then `sleep(BLINK_DELAY)` waits a quarter
of a second before the next toggle.

!!! info "Key idea"
    A program on a microcontroller usually never ends. It checks, changes, and
    waits, again and again, for as long as the power stays on. That's exactly
    how your costume's light show will run all night.

## Try it yourself

1. Change the speed. Set `BLINK_DELAY = 0.1`, then `BLINK_DELAY = 1`. Predict
   what each one will look like before you run it.
2. Make a nervous flicker. Change `BLINK_DELAY` to `0.05`. Does it still look
   like separate blinks, or does it start to look dim and steady instead?

## Check your understanding

1. What does the `import` word do?
2. What is a variable? Name one variable in this program.
3. Why does the `while True:` loop never stop on its own?
4. What does `led.toggle()` do each time it runs?
5. What pin number does every Raspberry Pi Pico use for its built-in LED?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    Your Pico runs MicroPython and your LED obeys! That's the first step
    toward a costume full of light.

**What's next:** In [Lab 2: Hardware Probe](02-probe.md), your Pico tests
every wire in the kit and tells you exactly what it finds.
