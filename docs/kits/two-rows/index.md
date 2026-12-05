---
title: Two Rows Kit
description: A kit with two rows of color LEDs, each with its own button, for two light shows at once or one show with a tunable setting.
image: kits/two-rows/two-rows-top.jpg
og:image: kits/two-rows/two-rows-top.jpg
social:
  cards: false
---
# Two Rows Kit

This kit has **two rows** of color LEDs, side by side, each with its own
button. There are multiple main templates.  One allows you to change the
pattern with the top button and a parameter of the pattern with the bottom button.

Another template allows rows work on their own, so two people can each pick their own
light show at the same time — or one person can play with both.

!!! tip "Pixel says..."
    <img src="../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Hi, I'm Pixel! Two rows means two light shows in one kit. Press your
    button, watch your row change, and let's light this up!

![Photo of the assembled Two Rows kit](./two-rows-top.jpg){ width="320" }
![Photo of the two 12mm push buttons used in this kit](./two-12mm-buttons.jpg){ width="320" }

## What You'll Learn

These labs start with one blinking light and end with a program that gives
each row 29 light shows of its own. Along the way you'll learn to:

- Run your first program on a real computer chip
- Read a **button press** in code
- Light up two NeoPixel strips at the same time
- Write a **probe** program that checks your wiring for you
- Use **functions** to turn one pattern idea into many patterns
- Build a small **state machine** where one button picks the mode and
  another button changes a setting

## What's in the Kit

| Part | Notes |
|------|-------|
| Raspberry Pi Pico | The small computer that runs your code |
| Two NeoPixel (WS2812B) strips, 13 pixels each | Row 1 and Row 2 |
| Two 12mm momentary push buttons | One next to each row |
| Breadboard and jumper wires | To connect everything with no soldering |
| Battery pack or USB cable | Powers the Pico and both strips |

## How the Parts Connect

Each row has its own strip and its own button, and the breadboard has two
separate ground rails — one for the pixels, one for the buttons.

| From | To | What it does |
|------|----|--------------|
| Row 1 strip **DIN** (data in) | Pico **GP1** | Sends colors to Row 1 |
| Row 2 strip **DIN** (data in) | Pico **GP0** | Sends colors to Row 2 |
| Button 1, one side | Pico **GP15** | The Pico reads Row 1's button here |
| Button 2, one side | Pico **GP14** | The Pico reads Row 2's button here |
| Both buttons, other side | A ground rail | Pressing connects the pin to ground |

!!! warning "Watch out!"
    <img src="../../img/mascot/warning.png" class="mascot-admonition-img" alt="Pixel holding up both hands">
    This board has **two** ground rails: a top rail for the pixels and a
    bottom rail for the buttons. Both rails need their own wire back to the
    Pico's **GND**. If only one rail is connected, the buttons still work
    and print their messages, but the pixels stay dark.

Each button uses the Pico's internal **pull-up resistor** (a part inside the
chip that holds the pin at 1), so no extra parts are needed. A pin reads 1
when its button is up and 0 when you press it.

## The config.py File

Every program reads its settings from one shared file called `config.py`.
You never have to remember a pin number — you just write
`config.NEOPIXEL_STRIP_1_PIN` and the right one fills in.

```python
--8<-- "src/kits/two-rows/config.py"
```

## Staying Safe on Battery Power

Each pixel has a red, a green and a blue LED inside. At full brightness,
each one can use about 20 milliamps (mA). Two rows of 13 pixels is 26
pixels in all:

\[
26 \times 3 \times 20 \text{ mA} = 1560 \text{ mA}
\]

That is a lot for a small battery pack. So every program multiplies its
colors by `BRIGHTNESS`. With `BRIGHTNESS = 0.2`, the most the kit can use
is about 310 mA — and the colors still look bright in a room.

## Getting Your Code onto the Kit

Use the `upload-code.sh` script to copy every lab onto the Pico at once.
Close Thonny first, because only one program can use the Pico at a time.

```bash
cd src/kits/two-rows
./upload-code.sh
```

This script also saves a copy of `11-two-button-main.py` as `main.py`, so
the kit starts its light show by itself as soon as it gets power.

## The Labs

Work through these in order. Each one adds one new idea.

| Lab | Title | Program |
|-----|-------|---------|
| 1 | [Blink the Onboard LED](01-blink-onboard-led.md) | `01-blink-onboard-led.py` |
| 2 | [Hardware Probe](02-probe.md) | `02-probe.py` |
| 3 | [Test the Buttons](03-test-buttons.md) | `03-test-buttons.py` |
| 4 | [Blink the Strips](04-blink-strips.md) | `04-blink-strips.py` |
| 10 | [Simple Patterns](10-simple-patterns-main.md) | `10-simple-patterns-main.py` |
| 11 | [Two Button Modes](11-two-button-main.md) | `11-two-button-main.py` |

Labs 1 to 4 test your parts. Lab 10 gives each row nine gentle patterns to
step through. Lab 11 puts almost thirty patterns in each row and uses the
second button to change a setting like speed or brightness.

!!! success "You've got this!"
    <img src="../../img/mascot/encouraging.png" class="mascot-admonition-img" alt="Pixel cheering you on">
    You don't need to know any of this yet. That's what the labs are for.
    Take it one lab at a time, and both rows will be glowing before you know it.

## What's Next

Start with [Lab 1: Blink the Onboard LED](01-blink-onboard-led.md). It runs
with no wiring at all.
