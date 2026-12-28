---
title: "Simon Kit: Load and Test"
description: "Upload the Simon programs and sounds to a Raspberry Pi Pico, then test the ring, buttons, speaker and voices one at a time."
---

# Load and Test

## Load the Files

1. Install MicroPython on the Pico. Use the download that matches your board.
2. Switch the box off and plug in the USB cable.
3. Quit Thonny, or choose **Run → Disconnect**.
4. In a terminal, go to the `src/kits/simon` folder and run:

```bash
./upload-code.sh
```

The script uses `mpremote` to copy the programs and sounds. It also saves the game as `main.py`, so
the box plays by itself when you switch it on.

To have computer voices until you [record your own](record-voices.md), run this before you upload:

```bash
tools/make-placeholder-audio.sh
```

## Run the Tests in Order

Open each program in Thonny and press Run. Or run it from the terminal:

```bash
mpremote run 02-test-neopixel.py
```

| Program | PASS looks like this |
|---------|----------------------|
| `01-blink-onboard-led.py` | The Pico's small LED blinks |
| `02-test-neopixel.py` | A white dot goes around once, then each corner gets its own color |
| `03-test-buttons.py` | Each button lights the quarter next to it, and the Shell prints its color |
| `04-test-speaker.py` | Four notes, then one note quiet, medium and loud |
| `05-test-voices.py` | All six sentences, with no problems listed |
| `06-simon-game.py` | The game |

Tests 01 and 03 run until you press **Stop**.

## Line Up the Ring

Your ring may be mounted at any angle. If test 02 puts the colors in the wrong corners, change
`TOP_PIXEL` in `config.py`, upload it again and rerun the test. Adding 6 turns the colors one corner
clockwise. Smaller numbers make smaller turns, so you can center each quarter on its button.

## Change the Settings

| Setting in `config.py` | What it changes |
|------------------------|-----------------|
| `MATCH_GOAL` | Patterns needed to win (7) |
| `CHANCES` | Mistakes that end the game (2) |
| `TURN_TIMEOUT_MS` | How long you may think (8000 ms) |
| `VOLUME` | Loudness, 0 to 100 (40) |
| `BRIGHTNESS` | Brightness of the ring, 0 to 1 (0.2) |

## If Something Goes Wrong

| What you see | What to check |
|--------------|---------------|
| No lights | DI, not DO. The ring's 5V on the + rail. Ring GND on the - rail |
| No sound at all | LRC and BCLK swapped, Vin on the + rail, nothing on SD |
| Notes but no voices | Run test 05. The sounds folder may not be on the Pico |
| A button does nothing | Use diagonal legs, and check its wire to the - rail |
| A button seems stuck down | Its two wires are on legs that are always joined |
| The box restarts when it gets loud | Fresh batteries, the capacitor, or a lower `VOLUME` |
| Works on USB but not on batteries | Diode direction, the switch, and power on VSYS |
