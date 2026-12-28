---
title: Color Buttons Kit
description: A light and sound toy for a two-year-old, with a ring of 24 color lights, four big buttons and a speaker.
social:
  cards: false
---
# Color Buttons Kit

This kit is a toy for a small child, about two years old. It has a ring of 24
color lights, four buttons and a speaker. Every press does something fun right
away, and there's no wrong answer.

!!! tip "Pixel says..."
    <img src="../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Hi, I'm Pixel! This time we're building for a very small friend. One
    press, one happy surprise. Let's light this up!

!!! note "New kit"
    The code passes a test on a computer. It hasn't been tried on a real kit yet.

## What You'll Learn

- Play a **note** (one musical sound) through a speaker
- Watch the buttons while a sound is still playing
- Switch between **modes** (different ways the toy behaves)
- Design a toy that fits the person who will use it

## What You'll Need

This kit uses the same parts as the
[Simon kit](https://dmccreary.github.io/open-study-buddy/kits/simon/). The
amplifier (the board that drives the speaker) is wired in a new way. If you
already built a Simon box, move its five wires to match the table below.

| Part | Notes |
|------|-------|
| Raspberry Pi Pico | The small computer that runs your code |
| NeoPixel ring, 24 pixels | The lights around the buttons |
| Four push buttons | Red, green, blue and yellow, inside the ring |
| MAX98357A amplifier and speaker | Makes the sounds |
| Three AA batteries, power switch and diode | Powers the toy. A diode lets power flow one way only. |
| Two 470 µF capacitors | Store a little extra power for the ring and for loud sounds |

## How the Parts Connect

The picture shows every wire. A dot means two things are joined.

![Wiring diagram for the Color Buttons kit: the Pico drives a 24-pixel ring from GP0, reads four buttons on GP12 to GP15, and sends sound to a MAX98357A amplifier on GP18 to GP21. The amplifier gets power from the 3V3 pin, and the ring gets power from the battery through VSYS.](img/hookup.png)

| From | To |
|------|----|
| Ring data in | Pico **GP0** |
| Red button (top left) | Pico **GP12** |
| Green button (top right) | Pico **GP13** |
| Blue button (bottom right) | Pico **GP14** |
| Yellow button (bottom left) | Pico **GP15** |
| Other leg of each button | **GND** |
| Amplifier **BCLK** | Pico **GP18** |
| Amplifier **LRC** | Pico **GP19** |
| Amplifier **DIN** | Pico **GP20** |
| Amplifier **GAIN** | Pico **GP21** |
| Amplifier **VIN** | Pico **3V3(OUT)**, pin 36 |
| Ring **5V** | Pico **VSYS** |
| Amplifier and ring **GND** | **GND** |

Put one capacitor between **VSYS** and **GND**. Put the other between the
amplifier's **VIN** and **GND**. Each stripe side goes on **GND**.

!!! warning "Watch out!"
    Power the amplifier from **3V3(OUT)**. It sounds much cleaner there.
    Keep `VOLUME` at 40 or lower, because this pin can only give a little power.

The full [schematic](img/schematic.png) shows the same circuit in symbols.
The batteries connect to **VSYS** through the switch and the diode.

## The Four Modes

| Mode | Name | What a press does |
|------|------|-------------------|
| 1 | Colors | The button's color fills the ring. You hear its note and name. |
| 2 | Music | Plays the next note of "Twinkle, Twinkle" |
| 3 | Rainbow | Adds one light. A full ring starts a party. |
| 4 | Firefly | Catches the flying light, which blinks and giggles |

**Grown-ups:** hold the red and green buttons together for 2 seconds to change
modes. The toy beeps once for mode 1, twice for mode 2, and so on. It
remembers the mode after you turn it off.

After one minute with no presses, the toy goes dark and quiet. Any button
wakes it up.

## Safety for Small Children

!!! warning "Watch out!"
    <img src="../../img/mascot/warning.png" class="mascot-admonition-img" alt="Pixel holding up both hands">
    Small children put things in their mouths. Ask an adult to check the box
    before anyone plays with it.

- Screw the box shut, with the batteries inside.
- Check that no button cap can be pulled off.
- Unplug the USB cable before play.
- Keep an adult nearby.

## Load the Code

Turn the power switch **off**, plug in the USB cable and close Thonny. Then run
these commands from the project folder:

```bash
cd src/kits/color-buttons
./upload-code.sh
```

The toy now starts by itself when you turn the switch on.

## Record Your Own Voice

The toy can say "Red!" or "Blue!" in a voice the child knows. Record the words,
then convert them by following the
[recording list](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/color-buttons/recordings/README.md).
Run `./upload-code.sh` again to copy them to the toy. Without recordings, the
toy plays notes only.

## Change the Settings

All the settings live in `config.py`. Lower `VOLUME` or `BRIGHTNESS` if the toy
is too loud or too bright.

```python
--8<-- "src/kits/color-buttons/config.py"
```

## The Program

??? note "Show the code for `06-color-buttons.py`"
    ```python
    --8<-- "src/kits/color-buttons/06-color-buttons.py"
    ```

## Try It Yourself

1. Change `MODE_HOLD_MS` in `config.py` to `3000`. How long must you hold now?
2. Find `SONG` in the program. Can you change it to play a different tune?

## Check Your Understanding

1. Why does the toy have no wrong answers?
2. Why does changing the mode take two buttons and a long hold?
3. Why should the box be screwed shut?

!!! success "Chapter complete!"
    <img src="../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrating">
    You built a toy that makes someone else smile. That's glowing work!

## What's Next

Ready for a memory game on the same box? Try the
[Simon kit](https://dmccreary.github.io/open-study-buddy/kits/simon/).
