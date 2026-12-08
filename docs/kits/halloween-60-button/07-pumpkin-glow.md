# Lab 7: Pumpkin Glow

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    No moving pixels this time — the whole strip breathes together, like a
    candle flickering inside a jack-o'-lantern. Let's light this up!

**Program file:** [`07-pumpkin-glow.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/07-pumpkin-glow.py)

## What you'll learn

- How `strip.fill(...)` sets every pixel at once
- How counting up and then back down creates a smooth "breathing" effect
- Why a glow should never go all the way down to zero
- How `range` can count by steps larger than 1

## What you'll need

- Your Pico wired to the 60-pixel strip
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## The program

This program fills the whole strip with orange, then slowly brightens it and
dims it, over and over, like a pumpkin candle flickering in the wind.

```python title="07-pumpkin-glow.py"
--8<-- "src/kits/halloween-60-button/07-pumpkin-glow.py"
```

Run it. The whole strip should glow orange, slowly getting brighter, then
slowly getting dimmer, in a steady breathing rhythm.

## How it works

### Filling the whole strip in one line

```python
strip.fill(fade(orange, level / 100))
```

`strip.fill(color)` sets **every** pixel on the strip to the same color in
one line, instead of looping over each one by hand. It's the fastest way to
make the whole strip glow the same shade.

### Counting brightness as a percent

```python
for level in range(LOWEST, 101, 2):
    strip.fill(fade(orange, level / 100))
    strip.write()
    sleep(DELAY)
```

`range(LOWEST, 101, 2)` counts from `LOWEST` up to 100, two at a time — the
third number in `range` is the **step**. Dividing `level` by `100` turns it
into a fraction from `0.10` to `1.0`, which `fade` (from
[Lab 6](06-orange-and-purple-chase.md#fading-a-color-with-a-fraction)) turns
into a dimmer or brighter orange.

### Never going fully dark

```python
LOWEST = 10              # the dimmest step (out of 100) so the pumpkin never goes dark
```

Instead of counting down to `0`, the dimming loop only goes down to `LOWEST`
(10 percent). A real candle never goes completely black between flickers —
keeping a small amount of glow makes the pumpkin feel lit the whole time,
instead of blinking off and on.

### Two loops make one full breath

```python
while True:
    # get brighter: count up from LOWEST to 100
    for level in range(LOWEST, 101, 2):
        ...
    # get dimmer: count back down from 100 to LOWEST
    for level in range(100, LOWEST - 1, -2):
        ...
```

One `for` loop counts up (brightening), and the next counts back down
(dimming). Together, one trip through both loops is one full "breath." The
outer `while True:` loop repeats that breath forever.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    `range(100, LOWEST - 1, -2)` counts *down* because its step is `-2`, a
    negative number. The `- 1` on `LOWEST - 1` makes sure `LOWEST` itself is
    included — `range`'s stop value is never included on its own.

## Try it yourself

1. Change `LOWEST` to `40`. Does the pumpkin still look like it's glowing, or
   does it look like it's just flickering between two brightnesses?
2. Change the step size from `2` to `5`. Does the breathing look smoother or
   choppier?
3. Try a different color, like a ghostly blue-white: `(160, 170, 255)`.

## Check your understanding

1. What does `strip.fill(...)` do differently from `strip[i] = ...`?
2. What is the third number inside `range(LOWEST, 101, 2)` called, and what
   does it control?
3. Why doesn't the glow dim all the way down to `0`?
4. How many loops does it take to make one full "breath," and what does each
   one do?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    Your whole strip breathes now, all on its own. Simple math, counted
    slowly, is all it took.

**What's next:** In [Lab 8: Candy Corn](08-candy-corn.md), you'll paint
sliding stripes across the strip using division and remainders.
