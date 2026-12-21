---
title: Button Ring Kit
description: Build a battery-powered light toy for small children with three big color buttons, a ring of 24 NeoPixels and a Raspberry Pi Pico.
---
# Button Ring Kit: Build a Light Toy for a Small Child

!!! mascot-welcome "Welcome to the Button Ring Kit"
    ![Pixel waving welcome](../../img/mascot/welcome.png){ class="mascot-admonition-img" }
    Three big buttons. Twenty-four lights. One very happy toddler! In this kit, we make a toy that even a two-year-old can play with. Let's light this up!

A ring of 24 lights goes around three big buttons. One button is red, one is green and one is blue. Press a button and the ring lights up in that color. A small **mode button** in the corner switches to a new way to play.

## What You Will Learn

After this lesson you will be able to:

- Wire a ring of lights and four buttons to a Raspberry Pi Pico.
- Run your project on batteries, with no computer.
- Test each part by itself before you put the parts together.
- Mix colors with red, green and blue.
- Design a toy that is fun and safe for a small child.

## Parts You Need

| Part | What it does |
|------|--------------|
| Raspberry Pi Pico | A tiny computer that runs your MicroPython programs |
| 24-pixel NeoPixel ring (WS2812B) | 24 lights in a circle. Each **pixel** (one dot of light) can be any color |
| Three big push buttons | Red, green and blue. Choose ones that small hands can press |
| One small push button | The mode button. It switches to the next way to play |
| Battery holder for three AA batteries | Gives the toy about 4.5 volts. Choose one with a cover that screws shut |
| Power switch | Turns the toy on and off |
| USB cable | Carries your code from your computer |

Each button is a **momentary** button. That means it is on only while you press it.

## Wiring

Turn the power switch off and unplug the USB cable before you wire. Then make each connection in this table.

| Part | Part pin | Pico pin | Pico name |
|------|----------|----------|-----------|
| Ring | DIN (data in) | 1 | GP0 |
| Ring | 5V | 39 | VSYS |
| Ring | GND | 38 | GND |
| Red button | one leg | 16 | GP12 |
| Green button | one leg | 17 | GP13 |
| Blue button | one leg | 19 | GP14 |
| Mode button | one leg | 20 | GP15 |
| All four buttons | other leg | 18 | GND |
| Battery holder **+** | goes through the power switch | 39 | VSYS |
| Battery holder **-** | black wire | 38 | GND |

![Wiring diagram: three AA batteries go through a power switch to VSYS, which powers the Pico and the 24-pixel ring. GP0 sends data to the ring. The red, green, blue and mode buttons connect GP12, GP13, GP14 and GP15 to ground](./img/circuit-diagram.png)

**Red** wires carry power. **Amber** wires carry signals, and **black** wires are **ground** (the return path for electricity). A dot means two wires are connected.

The buttons need no extra parts. Your code turns on a **pull-up resistor** inside the Pico, which holds each pin at 1. When you press a button, the pin reads 0.

### Why the Ring Uses VSYS

The Pico has two power pins that look alike. **VBUS** has power only when a USB cable is plugged in. **VSYS** has power from USB *or* from your batteries. Connect the ring to VSYS so it lights up in both cases.

!!! mascot-warning "Watch Out!"
    ![Pixel holding up both hands](../../img/mascot/warning.png){ class="mascot-admonition-img" }
    Turn the power switch **off** before you plug in the USB cable. With both on, USB power can flow back into the AA batteries. They are not made to be charged!

## Make It Safe for Small Children

Small children put things in their mouths. Ask an adult to check your toy with you before a child plays with it.

- Close the battery cover with its screw.
- Pull on each button cap and wire. They should all stay in place.
- Put the Pico and the wires inside a closed box.
- Stay with the child while they play.

The code helps too. The lights stay at one fifth of full brightness, and the toy has no fast flashing.

## Put the Settings on the Pico

Every program reads its pin numbers from `config.py`. Save this file on your Pico first.

```python
--8<-- "src/kits/button-ring/config.py"
```

Now all the programs know where your parts are.

Would you like to load every file at once? Close Thonny, then run this script on a Mac or Linux computer.

```bash
cd src/kits/button-ring
./upload-code.sh
```

The script copies every program and starts the toy.

## Lab 1: Blink the Onboard LED

This program checks that your Pico runs your code. It needs no wiring.

```python
--8<-- "src/kits/button-ring/01-blink-onboard-led.py"
```

The small light on the Pico blinks.

## Lab 2: Probe the Hardware

A **probe** is a program that checks your wiring. This one lights four pixels, then asks you to press each button by name.

Open [`02-probe.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/button-ring/02-probe.py) in Thonny and run it. You have 30 seconds to find each button.

You should see four lit pixels in a row: white, red, green and blue. The Shell ends with `TEST PASS` or a list of things to fix. If two button wires are swapped, it even tells you which lines to change in `config.py`.

## Lab 3: Test the Buttons

This program prints a message each time you press or release a button.

```python
--8<-- "src/kits/button-ring/03-test-buttons.py"
```

The Shell shows the name of each button and counts your presses. Check that each name matches the color of the button you pressed.

## Lab 4: Test the Ring

This program fills the ring with one color at a time. Then one white dot visits every pixel.

```python
--8<-- "src/kits/button-ring/04-test-neopixel.py"
```

The ring turns red, green, blue and white. Look for any pixel that stays dark.

## Lab 5: Find the Top Pixel

A ring has no first end, so your code needs to know which pixel is at the top. This program lets you move a white dot with the green and red buttons.

```python
--8<-- "src/kits/button-ring/05-find-top-pixel.py"
```

Move the white dot to the top of the ring. Then put the number from the Shell into `config.py` as `TOP_PIXEL`.

## Lab 6: Color Mixer

This program tests the buttons and the ring together. Hold two buttons at once to mix their colors.

```python
--8<-- "src/kits/button-ring/06-color-mixer.py"
```

The whole ring shows your mix. Here is what each pair makes:

| Hold these buttons | The ring turns |
|--------------------|----------------|
| Red and green | Yellow |
| Green and blue | Cyan (blue-green) |
| Red and blue | Magenta (pink-purple) |
| All three | White |

## Lab 7: Check the Batteries

This program turns the ring into a battery gauge.

```python
--8<-- "src/kits/button-ring/07-battery-check.py"
```

A full green ring means fresh batteries. Yellow means they are getting low, and red means it is time to change them.

With the USB cable plugged in, the program measures USB power instead. To test your batteries, save this program on the Pico as `main.py`. Then unplug the cable and turn on the power switch.

## Lab 8: The Toy

This is the program that small children play with. Every press makes light right away. Press the mode button to change the game.

| Mode | Name | What the big buttons do |
|------|------|-------------------------|
| 1 | Glow | Hold buttons to mix colors. Let go and the colors fade away |
| 2 | Comets | Each press sends a comet once around the ring |
| 3 | Fill up | Each press adds three pixels. A full ring becomes a spinning rainbow |
| 4 | Sparkle | Hold a button to fill the ring with sparkles |

```python
--8<-- "src/kits/button-ring/08-main-template.py"
```

One to four white pixels show the mode number. Then the ring waits for a button.

The Pico runs a file named `main.py` when it gets power. Save this program on the Pico as `main.py`, and the toy starts each time you turn on the switch. The `upload-code.sh` script does this for you.

## How Much Power Does It Use?

Each pixel holds a red, a green and a blue light. At full brightness, each of those uses about 20 **milliamps** (mA, a measure of electric current).

\[
24 \times 3 \times 20 \text{ mA} = 1440 \text{ mA}
\]

That is a lot for three AA batteries. So every program multiplies its colors by `BRIGHTNESS`, which is 0.2. Now the most the ring can use is about 290 mA.

A dark ring still uses a little power. Turn the switch off when playtime is over.

## Try It Yourself

- In Lab 8, change `PIXELS_PER_PRESS` from `3` to `6`. How many presses fill the ring now?
- In Lab 8, change `0.94` in `draw_glow` to `0.98`. Do the colors fade faster or slower?
- Watch a child play with the toy. Which mode do they like best? Add a fifth mode that they would love.

## Check Your Understanding

??? question "1. What does a button pin read when you press the button? (Click to reveal the answer)"
    0. The button connects the pin to ground. The pin goes back to 1 when you let go.

??? question "2. Why does the ring's 5V wire go to VSYS and not VBUS? (Click to reveal the answer)"
    VBUS has power only when a USB cable is plugged in. VSYS also has power from the batteries.

??? question "3. Which two buttons make yellow? (Click to reveal the answer)"
    Red and green.

??? question "4. What must you do before you plug in the USB cable? (Click to reveal the answer)"
    Turn the power switch off, so USB power stays out of the AA batteries.

!!! mascot-celebration "Great Work, Toy Maker!"
    ![Pixel celebrating](../../img/mascot/celebration.png){ class="mascot-admonition-img" }
    You built a real toy that someone else can play with! Every press is a tiny bit of your code making someone smile.

## What's Next

Try the [Ring 24 Kit](../ring-24/index.md) for 27 more patterns and games on a ring just like this one.
