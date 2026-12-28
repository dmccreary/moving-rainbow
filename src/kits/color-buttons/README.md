# Color Buttons Kit

A toy for a two-year-old: a 24-pixel NeoPixel ring, four buttons inside the
ring (red, green, blue, yellow), an amplifier with a speaker and a power
switch. Every press does something right away, and there is no wrong answer.

The hardware is the same as the [Simon kit](../simon/README.md), except for the
amplifier: this kit uses GP18 (BCLK), GP19 (LRC), GP20 (DIN) and GP21 (GAIN),
and powers it from 3V3(OUT). To run the other kit on the same box, move those
four signal wires or edit its `config.py`.

**Not yet tested on hardware.**

## Modes

**Grown-ups:** hold RED and GREEN together for 2 seconds to change modes. The
toy beeps and lights one quarter of the ring per mode number, and remembers
the mode when it is switched off.

| Mode | Name | What a press does |
|------|------|-------------------|
| 1 | Colors | The ring takes the button's color, with its note and name |
| 2 | Music | Plays the next note of "Twinkle, Twinkle"; the last note starts a party |
| 3 | Rainbow | Adds a light and a note; a full ring starts a party |
| 4 | Firefly | Catches the flying light, which blinks and giggles |

After a minute with no presses the toy goes dark and quiet. Any button wakes it.

## Setup

1. Turn the power switch **off**, plug in USB and quit Thonny.
2. Optional: record your own voice (see `recordings/README.md`), or run
   `tools/make-placeholder-audio.sh` for a computer voice.
3. Run `./upload-code.sh`.

| File | What it does |
|------|--------------|
| `config.py` | Pins, loudness, brightness and timing |
| `speaker.py` | Plays notes and WAV files |
| `01` to `05` | Test one part at a time |
| `06-color-buttons.py` | The toy (saved on the Pico as `main.py`) |

If the ring's colors are beside the wrong buttons, change `TOP_PIXEL` in
`config.py` (run `02-test-neopixel.py` to check).

## For a small child

- Screw the box shut, batteries included, so no small part can come out.
- Check that no button cap can be pulled off.
- Unplug the USB cable before play.
- Set `VOLUME` and `BRIGHTNESS` in `config.py` with the toy in your hands.
- Keep an adult nearby.

## Power

Three AA cells through a diode, as in the Simon kit. At `BRIGHTNESS = 0.15` a
full white ring draws about 0.25 A. Put a 470 uF capacitor across VSYS and GND.

**The amplifier runs from 3V3(OUT), pin 36, not VSYS.** On VSYS the sound was
distorted. Put a second 470 uF capacitor across the amplifier's VIN and GND.
Keep `VOLUME` at **40 or lower**, because 3V3(OUT) can only supply about
300 mA. If the lights flicker or the Pico restarts on loud sounds, lower it.

`circuit-diagram.py` draws the wiring pictures in `docs/kits/color-buttons/img/`.
The dark sleep still draws some current, so turn the switch off after play.
