---
title: Halloween 60-Pixel Costume Kit
description: A wearable light-up costume kit with a 60-pixel NeoPixel strip and one button. Press the button to flip through eleven spooky light shows.
image: kits/halloween-60-button/img/circuit-diagram.png
og:image: kits/halloween-60-button/img/circuit-diagram.png
---
# Halloween 60-Pixel Costume Kit

!!! tip "Pixel says..."
    <img src="../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Boo! Did I scare you? No? Well, your costume is about to. This kit turns a
    plain 60-pixel strip into comets, ghosts, bats, and fire — all with one
    button and one Pico. Let's light this up!

This kit is a **wearable** version of the Moving Rainbow strip. Tape or sew the
60-pixel strip onto a cape, hat, or bag, tuck the Pico and a USB battery pack
into a pocket, and press one button to flip between eleven Halloween light
shows.

## What You'll Learn

These labs take you from your very first blink all the way to a costume that
runs eleven light shows from one button. Along the way you'll learn to:

- Run your first program on a real computer chip
- Control a **60-pixel** NeoPixel strip safely, without overloading a USB
  battery pack
- Read a **button press** in code
- Use **decomposition** to work out a color for every pixel, one at a time
- Build **state** that remembers what happened on the last step (a falling
  drop, a blinking eye, a bolt of lightning)
- Combine every pattern into one **state machine** that one button can control

Every lab is a small, working program. You can run each one on its own.

## What's in the Kit

Your kit has everything you need for about **\$15**:

| Part | Approximate Cost | What it does |
|------|------------------|---------------|
| Raspberry Pi Pico | \$4.00 | The small computer that runs your code |
| 60-pixel NeoPixel strip (WS2812B) | \$7.00 | 60 individually controlled lights you sew or tape onto a costume |
| Momentary push button | \$0.25 | The one button that switches patterns |
| USB battery pack (power bank) | \$6.00 | Powers the Pico and strip so the costume works away from a computer |
| USB cable (matching the Pico and the power bank) | \$2.50 | Carries your code, and later the power |

*These are single-kit estimates from November 2026. Prices change, and buying
parts in packs costs less.*

!!! warning "Check your USB cable"
    <img src="../../img/mascot/warning.png" class="mascot-admonition-img" alt="Pixel holds up both hands">
    Make sure your cable is a **data cable**, not a charge-only cable. A
    charge-only cable powers the Pico, but your computer cannot see it. That
    looks exactly like a broken Pico.

## How the Parts Connect

![Wiring diagram for the Halloween 60-Pixel Costume Kit, showing a Raspberry Pi Pico connected to a 60-pixel NeoPixel strip and one push button, powered by a USB battery pack plugged into the Pico's USB port](img/circuit-diagram.png)

Follow the colors: **red** wires carry *power*, **amber** wires carry *data
and the button signal*, and **black** wires are *ground* (the shared return
path). A dot means two wires are joined. Wires that simply cross with no dot
are *not* connected — they just pass over each other.

- The strip's **DIN** (data-in) goes to **GP0** (physical pin 1).
- The strip's **+5V** goes to **VBUS** (physical pin 40), the 5 volts that
  comes straight from USB.
- The strip's **GND** goes to any **GND** pin (physical pin 38 works well).
- The button goes from **GP15** (physical pin 20) to a **GND** pin (physical
  pin 18).
- A **USB battery pack** plugs into the Pico's own USB connector. There is no
  separate battery holder or power switch in this kit — the power bank *is*
  the power switch.

The button uses the Pico's *internal pull-up resistor*, so its other side
connects straight to ground — no extra resistor needed.

!!! tip "Pixel's tip"
    <img src="../../img/mascot/tip.png" class="mascot-admonition-img" alt="Pixel shares an idea">
    A NeoPixel strip has an input end and an output end. Look for the arrows
    printed on the strip, or the letters **DIN** and **DOUT**. Wire the Pico to
    the **DIN** end. A strip wired backward stays dark the whole time, even
    though the wiring looks perfect.

## The Pin Map

Every program in this kit reads its pin numbers from one shared file called
`config.py`.

```python title="config.py"
--8<-- "src/kits/halloween-60-button/config.py"
```

Because every program starts with `import config`, you never have to remember
pin numbers. You write `config.NEOPIXEL_PIN` and the right number fills in.

## Get the Code onto the Pico

**Uploading** means copying files from your computer onto the Pico. The Pico
keeps them even after you unplug it and put on your costume.

The quickest way uses a helper program named `mpremote`. A grown-up helper can
run this command from the kit's folder:

```bash
# copy every program in this folder onto the Pico
./upload-code.sh
```

!!! tip "Pixel's tip"
    <img src="../../img/mascot/tip.png" class="mascot-admonition-img" alt="Pixel shares an idea">
    Only one program can talk to the Pico at a time. If the upload fails,
    quit or disconnect Thonny first, then try again.

You can also copy files one at a time with Thonny. Open a file, choose
**File > Save as**, pick **Raspberry Pi Pico**, and keep the same file name.
Every lab needs `config.py` on the Pico too, except Lab 1.

## Power Safety

A USB port, and most USB battery packs, can supply about 500 to 1000
milliamps (mA) safely. One pixel at full white uses about 60 mA. All 60
pixels at full white would need about **3,600 mA** — far more than a USB
battery pack is built for.

So every program in this kit multiplies its colors by `BRIGHTNESS` from
`config.py`, which is set to `0.25` (one quarter). That keeps the worst case
under 1,000 mA. [Lab 2](02-probe.md) shows you the exact math for your strip.

!!! warning "Keep BRIGHTNESS at 0.3 or lower"
    <img src="../../img/mascot/warning.png" class="mascot-admonition-img" alt="Pixel holds up both hands">
    Raising `BRIGHTNESS` makes the costume brighter, but it also draws more
    current. Above about `0.3` on battery power, the Pico can brown out
    (lose power and restart) when many pixels light at once. Dimmer and
    steady beats bright and glitchy.

## Your Labs

Do the labs in order. Each one tests one idea, and the first few test your
wiring before you build anything that depends on it.

| Lab | Program | What you do |
|-----|---------|---------------|
| [Lab 1: Blink the Onboard LED](./01-blink-onboard-led.md) | `01-blink-onboard-led.py` | Check that Python runs on your Pico |
| [Lab 2: Hardware Probe](./02-probe.md) | `02-probe.py` | Test `config.py`, your wiring, the strip, and the button |
| [Lab 3: Blink the First Pixel](./03-blink-first-pixel.md) | `03-blink-first-pixel.py` | Blink one pixel on the strip |
| [Lab 4: Move a Pixel](./04-move-pixel.md) | `04-move-pixel.py` | Move one lit pixel down the whole strip |
| [Lab 5: Button Test](./05-button-test.md) | `05-button-test.py` | Read the button and print what you see |
| [Lab 6: Orange and Purple Chase](./06-orange-and-purple-chase.md) | `06-orange-and-purple-chase.py` | Two fading comets that pass through each other |
| [Lab 7: Pumpkin Glow](./07-pumpkin-glow.md) | `07-pumpkin-glow.py` | The whole strip breathes like a jack-o'-lantern |
| [Lab 8: Candy Corn](./08-candy-corn.md) | `08-candy-corn.py` | Sliding stripes built from `//` and `%` |
| [Lab 9: Spooky Sparkle](./09-spooky-sparkle.md) | `09-spooky-sparkle.py` | Random sparks that fade out, step by step |
| [Lab 10: Ghost Drift](./10-ghost-drift.md) | `10-ghost-drift.py` | A fading ghost that bounces off both ends |
| [Lab 11: Monster Eyes](./11-monster-eyes.md) | `11-monster-eyes.py` | A list of eyes that each blink on their own schedule |
| [Lab 12: Blood Drip](./12-blood-drip.md) | `12-blood-drip.py` | A drop that grows, falls, speeds up, and pools |
| [Lab 13: Bat Swarm](./13-bat-swarm.md) | `13-bat-swarm.py` | A swarm of bats, each with its own speed |
| [Lab 14: Cauldron Bubbles](./14-cauldron-bubbles.md) | `14-cauldron-bubbles.py` | A list of bubbles that grows and shrinks as they rise and pop |
| [Lab 15: Jack-o'-Lantern Fire](./15-jack-o-lantern-fire.md) | `15-jack-o-lantern-fire.py` | The classic fire algorithm: heat that cools, drifts, and sparks |
| [Lab 16: Lightning Storm](./16-lightning-storm.md) | `16-lightning-storm.py` | A state machine: calm, flash, dark, and glow |
| [Lab 20: The Main Template](./20-main-template.md) | `20-main-template.py` | All eleven patterns in one program, switched by one button |

## Wearing the Costume

- Tape or sew the strip so the **DIN** end is closest to the Pico, with a
  little slack at every joint you plan to move or bend.
- Tuck the Pico and the battery pack somewhere they won't get bumped or bent —
  a small pocket or a pouch sewn to the inside of the costume works well.
- Keep the electronics away from water and away from anything that gets hot.
  If the costume needs cleaning, take the electronics out first.

## Troubleshooting

| What you see | What to try |
|---------------|---------------|
| Thonny cannot find the Pico | Try a different USB cable. Use a data cable, not a charge-only cable |
| `ImportError: no module named 'config'` | Save `config.py` onto the Pico (see **Get the Code onto the Pico**) |
| The strip stays dark | Check that the data wire goes to **DIN**, not **DOUT**. Check the +5V and ground wires |
| Only part of the strip lights | A solder joint or cut point further down the strip may be broken |
| Colors look wrong (for example, green where you expect red) | Some strips wire red, green, and blue in a different order. [Lab 3](03-blink-first-pixel.md) is a good place to check this |
| The Pico restarts when many pixels light at once | Too much current is being drawn. Lower `BRIGHTNESS` in `config.py` ([see Power Safety](#power-safety)) |
| The button does nothing | Run [Lab 5](05-button-test.md). Check that the button really connects **GP15** to a **GND** pin |
| `02-probe.py` says `TEST FAIL` | Read the lines above `TEST FAIL` — each one names the exact wire to check |

## Words to Know

| Word | What it means |
|------|-----------------|
| **Pixel** | One light on the strip |
| **NeoPixel** | An addressable RGB LED (a light you can set to any color, one at a time) |
| **GPIO** | A pin your code can read or control (short for general purpose input/output) |
| **Decomposition** | Breaking a big job, like a whole light show, into one small job per pixel |
| **State** | A value a program remembers from one step to the next, like a drop's height or a bolt's brightness |
| **State machine** | A program that is always in exactly one of a few named modes |
| **Config file** | One file that holds every pin number and setting, so every program agrees |
| **Brightness scale** | A fraction (like `0.25`) that every color is multiplied by, to keep current draw safe |

## Check Your Understanding

1. Why does the strip's data wire matter which end it connects to?
2. Why is `BRIGHTNESS` set to `0.25` instead of `1.0` in `config.py`?
3. What does the button's *internal pull-up resistor* mean for how it's wired?
4. What does `config.py` do for every program in this kit?

!!! success "Kit complete!"
    <img src="../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    You've wired a wearable light show: a strip, a button, and a battery pack
    that goes wherever you go. Now let's teach it some tricks!

**What's next:** Start with [Lab 1: Blink the Onboard LED](./01-blink-onboard-led.md).

## Source Code

The whole kit lives in one folder,
[`src/kits/halloween-60-button/`](https://github.com/dmccreary/moving-rainbow/tree/master/src/kits/halloween-60-button).
The wiring diagram is drawn by `circuit-diagram.py` in that folder.
