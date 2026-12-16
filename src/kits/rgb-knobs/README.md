# RGB Knobs Kit

Three knobs, one each for red, green and blue, that control 12 NeoPixels, plus a mode button. It teaches how
computers mix colors from three numbers.

This kit contains:

- A Raspberry Pi Pico
- 12 NeoPixels (WS2812B) with data on GPIO 0
- Three potentiometers
- A mode button on GPIO 15

The student page is in `docs/kits/rgb-knobs/`. `circuit-diagram.py` draws its wiring diagram on a computer.

All pins are set in `config.py`. Save it on the Pico along with the programs.

## Wiring

| Part | Part pin | Pico |
|------|----------|------|
| NeoPixels | data in | GPIO 0 |
| NeoPixels | 5V | VBUS |
| NeoPixels | GND | GND |
| Red knob (bottom) | middle leg | GPIO 26 |
| Green knob (middle) | middle leg | GPIO 27 |
| Blue knob (top) | middle leg | GPIO 28 |
| Mode button | one leg | GPIO 15 |
| Mode button | other leg | GND |
| Each knob | one outer leg | 3V3(OUT) |
| Each knob | other outer leg | GND |

Power the knobs from 3V3, never from 5V. A Pico pin can be damaged by 5 volts.
If a knob counts down when you turn it clockwise, swap its two outer wires.

## Programs

| File | What it does |
|------|--------------|
| `01-blink-onboard-led.py` | Checks that the Pico runs MicroPython |
| `02-blink-neopixel.py` | Blinks pixel 0 red |
| `03-knob-test.py` | Prints each knob's value and lights one pixel per knob |
| `04-color-mixer.py` | Mixes a color with the three knobs |
| `05-color-recipe.py` | Shows a bar for each color beside the mixed color |
| `06-color-match-game.py` | Game: match the secret color |
| `07-comet-controls.py` | The knobs set a comet's color, speed and tail length |
| `main-template.py` | Labs 04 to 07 in one program; the button changes the mode |
| `probe.py` | Not a lab: checks the pixel colors and count, and shows which pin each knob uses |

To run a program with no computer attached, save a copy on the Pico as `main.py`:

```bash
mpremote cp 04-color-mixer.py :main.py
```

## Uploading

```bash
./upload-code.sh
```

Quit or disconnect Thonny first.

## What has been tested

On 2026-12-16 the knob positions and directions, Labs 01 to 07, `main-template.py` and the mode
button on GPIO 15 were run on a real kit. `probe.py` has been started but its knob report has not
been checked.
