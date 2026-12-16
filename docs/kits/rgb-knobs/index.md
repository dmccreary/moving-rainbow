# RGB Knobs Kit: Mix Any Color with Three Knobs

!!! mascot-welcome "Welcome to the RGB Knobs Kit"
    ![Pixel waving welcome](../../img/mascot/welcome.png){ class="mascot-admonition-img" }
    Three knobs, twelve lights and millions of colors! You turn red, green and blue, and we watch them mix. Let's light this up!

## What You Will Learn

After this lesson you will be able to:

- Wire 12 pixels, three knobs and a button to a Raspberry Pi Pico.
- Read a knob with your code.
- Mix colors from three numbers: red, green and blue.
- Use a button to switch between programs.

## Parts You Need

| Part | What it does |
|------|--------------|
| Raspberry Pi Pico | A tiny computer that runs your MicroPython programs |
| 12 NeoPixels (WS2812B) | 12 lights. Each **pixel** (one dot of light) can be any color |
| Three potentiometers | Knobs. A **potentiometer** is a part that changes a voltage when you turn it |
| Push button | The **mode button**. It switches from one program to the next |
| Breadboard and jumper wires | Connect the parts without soldering |
| USB cable | Brings power and carries your code |

## Wiring

Unplug the USB cable before you wire. Then make each connection in this table.

| Part | Part pin | Pico pin | Pico name |
|------|----------|----------|-----------|
| NeoPixels | DIN (data in) | 1 | GP0 |
| NeoPixels | 5V | 40 | VBUS |
| NeoPixels | GND | 38 | GND |
| Red knob (bottom) | middle leg | 31 | GP26 |
| Green knob (middle) | middle leg | 32 | GP27 |
| Blue knob (top) | middle leg | 34 | GP28 |
| Each knob | one outer leg | 36 | 3V3(OUT) |
| Each knob | other outer leg | any GND | GND |
| Mode button | one leg | 20 | GP15 |
| Mode button | other leg | 18 | GND |

![Wiring diagram: GP0 sends data to the 12 NeoPixels, VBUS powers them, three knobs connect their middle legs to GP28, GP27 and GP26 and share 3.3 volt and ground wires, and the mode button connects GP15 to ground](./img/circuit-diagram.png)

**Red** wires carry 5 volt power and **pink** wires carry 3.3 volt power. **Amber** wires carry signals, and **black** wires are ground. A dot means two wires are connected.

!!! mascot-warning "Watch Out!"
    ![Pixel holding up both hands](../../img/mascot/warning.png){ class="mascot-admonition-img" }
    Power the knobs from **3V3**, not 5V. Five volts can damage a Pico pin. Check this wire twice before you plug in.

## Put the Settings on the Pico

Every program reads its pin numbers from `config.py`. Save this file on your Pico first.

```python
--8<-- "src/kits/rgb-knobs/config.py"
```

Now all the programs know where your parts are.

## Lab 1: Blink the Onboard LED

This program checks that your Pico runs your code.

```python
--8<-- "src/kits/rgb-knobs/01-blink-onboard-led.py"
```

The small light on the Pico blinks.

## Lab 2: Blink a NeoPixel

This program blinks `strip[0]`, the first pixel.

```python
--8<-- "src/kits/rgb-knobs/02-blink-neopixel.py"
```

Pixel 0 blinks red.

## Lab 3: Test the Knobs

This program prints a number from 0 to 255 for each knob.

```python
--8<-- "src/kits/rgb-knobs/03-knob-test.py"
```

Each knob changes one number and the brightness of one pixel.

## Lab 4: Color Mixer

This program uses your three numbers as one color.

```python
--8<-- "src/kits/rgb-knobs/04-color-mixer.py"
```

All 12 pixels show your mix. Red and green together make yellow.

## Lab 5: Color Recipe

This program shows how much of each color is in your mix.

```python
--8<-- "src/kits/rgb-knobs/05-color-recipe.py"
```

You see a red bar, a green bar, a blue bar and then the mixed color.

## Lab 6: Color Match Game

This program is a game. Turn the knobs to match a secret color.

```python
--8<-- "src/kits/rgb-knobs/06-color-match-game.py"
```

Half the pixels show the secret color. When your half is close enough, the pixels flash.

## Lab 7: Comet Controls

This program gives each knob a new job: color, speed and tail length.

```python
--8<-- "src/kits/rgb-knobs/07-comet-controls.py"
```

A comet circles the pixels and changes as you turn the knobs.

## Put It All Together

This program holds Labs 4 to 7. Each press of the mode button moves to the next one.

| Mode | What it does |
|------|--------------|
| 1 | Color mixer |
| 2 | Color recipe |
| 3 | Color match game |
| 4 | Comet |

```python
--8<-- "src/kits/rgb-knobs/main-template.py"
```

The Pico runs a file named `main.py` when it gets power. Save this program on the Pico as `main.py` to use your kit without a computer.

## Try It Yourself

- In Lab 2, change `strip[0]` to `strip[5]`. Predict which pixel will blink.
- In the match game, change `CLOSE_ENOUGH` to `20`. Is the game easier or harder?

## Check Your Understanding

??? question "1. Which two colors make yellow? (Click to reveal the answer)"
    Red and green.

??? question "2. What number does a knob give when it is all the way up? (Click to reveal the answer)"
    255.

??? question "3. Why do the knobs use 3V3 and not 5V? (Click to reveal the answer)"
    A Pico pin can be damaged by 5 volts.

!!! mascot-celebration "Great Work, Color Mixer!"
    ![Pixel celebrating](../../img/mascot/celebration.png){ class="mascot-admonition-img" }
    You turned three numbers into any color you like! Every screen you look at mixes color this way.

## What's Next

Try the [Ring 24 Kit](../ring-24/index.md) to make patterns that go around in a circle.
