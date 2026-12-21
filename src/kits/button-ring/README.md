# Button Ring Kit

A battery-powered light toy for children as young as two. Three big, easy-to-press buttons (red, green
and blue) sit inside a ring of 24 NeoPixels, and each button makes light in its own color.

This kit contains:

- A Raspberry Pi Pico
- A 24-pixel NeoPixel ring (WS2812B)
- Three big momentary push buttons in the center of the ring: red, green and blue
- One small red momentary push button in a corner, outside the ring: the mode button
- A holder for three AA batteries and a power switch

The student page is in `docs/kits/button-ring/`. `circuit-diagram.py` draws its wiring diagram on a computer.

All pins are set in `config.py`. Save it on the Pico along with the programs.

## Wiring

| Part | Part pin | Pico | Physical pin |
|------|----------|------|--------------|
| Ring | data in | GPIO 0 | 1 |
| Ring | 5V | VSYS | 39 |
| Ring | GND | GND | 38 |
| Red button | one leg | GPIO 12 | 16 |
| Green button | one leg | GPIO 13 | 17 |
| Blue button | one leg | GPIO 14 | 19 |
| Mode button | one leg | GPIO 15 | 20 |
| All four buttons | other leg | GND | 18 |
| Battery holder + | through the power switch | VSYS | 39 |
| Battery holder - | | GND | 38 |

The buttons need no resistors. The programs turn on the Pico's internal pull-ups, so a button reads 1
when released and 0 when pressed.

## Power

**Connect the ring's 5V wire to VSYS, not VBUS.** VBUS has power only when a USB cable is plugged in,
so a ring on VBUS works at your desk and then stays dark on batteries. VSYS has power either way.

**Turn the power switch off before you plug in a USB cable.** With both on, USB power can flow backward
into the AA batteries, which are not made to be charged. To protect against a forgotten switch, put
a Schottky diode (such as a 1N5817) between the switch and VSYS, with its striped end toward VSYS. It
uses up a few tenths of a volt.

All 24 pixels at full white would draw about 1.4 amps. `BRIGHTNESS` in `config.py` is 0.2, and every
program multiplies its colors by it, so the worst case is about 290 mA. The Pico and a dark ring still
use some power, so turn the switch off when playtime is over.

## Safety for Small Children

Use a battery holder with a cover that closes with a screw, and make sure that no button cap, screw or
wire can come loose. Small parts are a choking hazard.

## Programs

Run these in order the first time you wire up the kit.

| File | What it does |
|------|--------------|
| `01-blink-onboard-led.py` | Checks that the Pico runs MicroPython. No wiring needed |
| `02-probe.py` | Checks the pins and the ring, asks for each button by name and ends with TEST PASS or TEST FAIL |
| `03-test-buttons.py` | Prints each press and release and counts the presses. Does not use the ring |
| `04-test-neopixel.py` | Fills the ring with red, green, blue and white, then checks one pixel at a time |
| `05-find-top-pixel.py` | Use the buttons to find the pixel at the top, then set `TOP_PIXEL` in `config.py` |
| `06-color-mixer.py` | Tests the buttons and ring together: hold two or three buttons to mix colors |
| `07-battery-check.py` | Turns the ring into a battery gauge |
| `08-main-template.py` | The toy: four modes, changed with the mode button |

### The Toy's Modes

| Mode | Name | What the big buttons do |
|------|------|-------------------------|
| 1 | Glow | Hold buttons to mix colors. Let go and they fade away |
| 2 | Comets | Each press sends a comet once around the ring |
| 3 | Fill up | Each press adds three pixels. A full ring turns into a spinning rainbow |
| 4 | Sparkle | Hold a button to fill the ring with sparkles |

### Checking the Batteries

With USB plugged in, `07-battery-check.py` measures the USB power. To measure the batteries, save it as
`main.py`, unplug USB, then turn on the power switch:

```bash
mpremote cp 07-battery-check.py :main.py
```

Run `./upload-code.sh` again to put the toy back.

## Uploading

```bash
./upload-code.sh
```

It uploads every program, saves `08-main-template.py` as `main.py` and restarts the Pico, so the toy
starts whenever the power goes on. Turn the battery switch off and quit Thonny first.

## What has been tested

On 2026-12-17 these checks were run on a real kit (Raspberry Pi Pico, MicroPython 1.29.0, USB power):

| Check | Result |
|-------|--------|
| Ring | A person saw white, red, green and blue in the right order, so the data wire, color order and pixel count are correct |
| Buttons | All four showed clean presses and releases in `03-test-buttons.py`, and a person confirmed that the names match the button colors |
| `02-probe.py` | Ran to the end, but no buttons were pressed in time. The wait is now 30 seconds per button, and a full TEST PASS is still to be done |
| Top pixel | A person confirmed that pixel 0 is at the top, so `TOP_PIXEL = 0`. The dot did not need to be moved, so the buttons in `05-find-top-pixel.py` have not been tried |
| `08-main-template.py` | A person played with all four modes, and they all work |
| `upload-code.sh` | Uploaded every file and started the toy |

Programs 04, 06 and 07 and battery power have not been tried on the kit yet. Every program was also run on a
computer with stand-ins for the pins, buttons and ring.
