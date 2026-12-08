# Lab 3: Blink the First Pixel

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    This is the moment your strip comes alive! One little pumpkin-orange
    pixel, blinking all on its own. Every light show in this kit grows out of
    this one idea. Let's light this up!

**Program file:** [`03-blink-first-pixel.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/03-blink-first-pixel.py)

## What you'll learn

- How to talk to a NeoPixel strip for the first time
- What a **color tuple** like `(255, 80, 0)` means
- Why colors get multiplied by `BRIGHTNESS` before they reach the strip
- Why `strip.write()` is the line that actually shows a change

## What you'll need

- Your Pico wired to the 60-pixel strip, as shown in the
  [kit's wiring diagram](index.md#how-the-parts-connect)
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## The program

This program blinks just the first pixel of the strip, in orange.

```python title="03-blink-first-pixel.py"
--8<-- "src/kits/halloween-60-button/03-blink-first-pixel.py"
```

Run it. The very first pixel on your strip — the one closest to the **DIN**
wire — should blink orange, on for half a second and off for half a second.

## How it works

### A color is three numbers

```python
orange = (int(255 * BRIGHTNESS), int(80 * BRIGHTNESS), 0)
off = (0, 0, 0)
```

A NeoPixel color is a **tuple** (a group of values in parentheses) of three
numbers: how much red, how much green, and how much blue, each from 0 to 255.
`(255, 80, 0)` is full red, a little green, and no blue — a warm pumpkin
orange. `(0, 0, 0)` is every color turned off, which looks black.

Notice that `orange` isn't written as plain `(255, 80, 0)`. Each number is
multiplied by `BRIGHTNESS` first. That's the same safety idea from
[Lab 2](02-probe.md#checking-configpy-makes-sense): a smaller `BRIGHTNESS`
means a dimmer pixel, which means less current drawn from your battery pack.

### One pixel, by its position

```python
strip[0] = orange     # pixel 0 is the first pixel on the strip
strip.write()         # send the colors to the strip
```

`strip[0]` reaches into the strip and sets just one pixel — the one at
position 0, the very first one. Setting `strip[0]` only changes a number in
the Pico's memory. Nothing on the strip changes until `strip.write()` sends
every pixel's color down the data wire in one burst.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    Why separate "set the color" from "show it"? Because a light show usually
    changes many pixels before it's ready to display them. Setting all 60
    pixels and then calling `strip.write()` once is much faster than writing
    after every single pixel.

### Blink by alternating and waiting

```python
while True:
    strip[0] = orange
    strip.write()
    sleep(BLINK_DELAY)
    strip[0] = off
    strip.write()
    sleep(BLINK_DELAY)
```

This is the same blink idea from [Lab 1](01-blink-onboard-led.md), but now
with a strip pixel instead of the Pico's built-in LED: set a color, show it,
wait, set it off, show it, wait, and repeat forever.

## Try it yourself

1. Change the color. Try `(0, 255, 0)` for green, or pick your own three
   numbers for `orange`.
2. Blink a different pixel. Change every `strip[0]` in the program to
   `strip[5]`. Which physical pixel lights up now?
3. Make it blink faster or slower by changing `BLINK_DELAY`.

## Check your understanding

1. What do the three numbers in a color tuple like `(255, 80, 0)` mean?
2. Why is each color multiplied by `BRIGHTNESS` before it's used?
3. What is the difference between setting `strip[0]` and calling
   `strip.write()`?
4. What would `strip[0] = (0, 0, 255)` show on the strip?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    Your strip is alive! One pixel, one color, one blink — and now you know
    everything you need to light up all 60.

**What's next:** In [Lab 4: Move a Pixel](04-move-pixel.md), you'll make that
pixel travel down the whole strip.
