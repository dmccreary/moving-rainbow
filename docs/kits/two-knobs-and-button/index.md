---
title: Two Knobs and Button Kit
description: A kit with two rotary encoder knobs and one button controlling a 12-pixel LED strip, ideal for very young learners.
image: kits/two-knobs-and-button/two-knobs-front.jpg
og:image: kits/two-knobs-and-button/two-knobs-front.jpg
social:
  cards: false
---
# Two Knobs and Button Kit

![Front of box with two nobs and a button](./two-knobs-front.jpg)

This kit has **two rotary encoder knobs** you can spin, each with its own
built-in push button, plus one more standalone push button — all
controlling a single 12-pixel strip of color LEDs. Turning a knob changes
the lights right away, no waiting.

This kit is ideal for young learners 18-months to three years that have difficulty moving small switches.

!!! tip "Pixel says..."
    <img src="../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Hi, I'm Pixel! Knobs are my favorite input — spin one and watch the
    lights react instantly. Let's light this up!

## What You'll Learn

These labs start with one blinking light and end with an eleven-mode light
show controlled entirely by your knobs and a button. Along the way you'll
learn to:

- Run your first program on a real computer chip
- Read a **rotary encoder** (a knob that reports which way it turns) in
  code
- Keep a knob's reading from skipping around with **software debouncing**
- Make one full turn of a knob always cover a value's whole range
- Build a **state machine** where a button switches between many light
  patterns

## What's in the Kit

| Part | Notes |
|------|-------|
| Raspberry Pi Pico | The small computer that runs your code |
| 12-pixel NeoPixel (WS2812B) strip | A short strip, easy to see every pixel |
| Two rotary encoder knobs | Each with its own built-in push button |
| One standalone momentary push button | Wired straight to ground |
| Breadboard and jumper wires | To connect everything with no soldering |
| Battery pack or USB cable | Powers the Pico and the strip |

## How the Parts Connect

| From | To | What it does |
|------|----|--------------|
| Strip **DIN** (data in) | Pico **GP0** | Sends colors to the strip |
| Knob 1, pin **A** (CLK) | Pico **GP2** | Reports Knob 1's turning |
| Knob 1, pin **B** (DT) | Pico **GP3** | Reports Knob 1's direction |
| Knob 1's built-in button | Pico **GP4** | Reads a click straight down on Knob 1 |
| Knob 2, pin **A** (CLK) | Pico **GP6** | Reports Knob 2's turning |
| Knob 2, pin **B** (DT) | Pico **GP7** | Reports Knob 2's direction |
| Knob 2's built-in button | Pico **GP8** | Reads a click straight down on Knob 2 |
| Standalone button, one side | Pico **GP15** | The Pico reads the button here |
| Every ground wire | Pico **GND** | The shared return path for every part |

Every input on this kit — both knobs and both kinds of button — uses the
Pico's internal **pull-up resistor** (a part inside the chip that holds a
pin at 1). Each pin reads 1 when nothing is happening and 0 the moment you
turn a knob's switch or press a button.

!!! tip "Pixel's tip"
    <img src="../../img/mascot/tip.png" class="mascot-admonition-img" alt="Pixel points upward">
    If turning a knob changes the wrong value, or clockwise does the
    opposite of what you expect, that's not broken — it's just a direction
    to swap in the code. Every lab in this kit explains exactly where.

## The config.py File

Every program reads its settings from one shared file called `config.py`.
You never have to remember a pin number — you just write
`config.ROTARY_ENCODER_1_PIN_A` and the right one fills in.

```python
--8<-- "src/kits/two-knobs-and-button/config.py"
```

## Getting Your Code onto the Kit

Use the `upload-code.sh` script to copy every lab onto the Pico at once.
Close Thonny first, because only one program can use the Pico at a time.

```bash
cd src/kits/two-knobs-and-button
./upload-code.sh
```

To make the kit start its light show by itself, save `20-main-template.py`
on the Pico with the name `main.py` (this repository already keeps a copy
named `main.py` for you). The Pico runs `main.py` every time it gets power.

## The Labs

Work through these in order. Each one adds one new idea.

| Lab | Title | Program |
|-----|-------|---------|
| 1 | [Blink the Onboard LED](01-blink-onboard-led.md) | `01-blink-onboard-led.py` |
| 2 | [Hardware Probe](02-probe.md) | `02-probe.py` |
| 3 | [Rotary Color](03-rotary-color.md) | `03-rotary-color.py` |
| 4 | [Color Wheel and Moving Pixel](04-wheel-move.md) | `04-wheel-move.py` |
| 7 | [Button Test](07-button-test.md) | `07-button-test.py` |
| 20 | [Main Template (All Modes)](20-main-template.md) | `20-main-template.py` |

Labs 1 and 2 test your parts. Labs 3 and 4 teach you to read a knob
cleanly. Lab 7 checks all three buttons. Lab 20 puts eleven light patterns
in one program, with the standalone button switching between them.

!!! success "You've got this!"
    <img src="../../img/mascot/encouraging.png" class="mascot-admonition-img" alt="Pixel cheering you on">
    You don't need to know any of this yet. That's what the labs are for.
    Take it one lab at a time, and you'll be spinning up light shows in no
    time.

## What's Next

Start with [Lab 1: Blink the Onboard LED](01-blink-onboard-led.md). It runs
with no wiring at all.
