# Lab 4: Blink the Strips

This program does not need the buttons at all. The two rows take turns:
Row 1 blinks red, then Row 2 blinks blue. Pixel 0 of whichever row is lit
glows green, so you can see which end of the row the pixel numbers start
from.

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Time to light up both strips! Watch closely for the green pixel — it
    marks pixel 0, and you'll use that trick in almost every lab from here
    on. Let's light this up!

**Program file:** [`04-blink-strips.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/two-rows/04-blink-strips.py)

## What You'll Learn

- Control two NeoPixel strips from one program
- Write a small **function** that one lab can reuse again and again
- Find pixel 0 on a real strip by looking for a marker color

## What You'll Need

- Your kit wired as shown on the [kit page](index.md#how-the-parts-connect)
- `config.py` saved on the Pico
- Thonny open on your computer

## The Program

This program defines two small functions, `light_row` and `clear_row`,
then calls them in turn, one row at a time.

```python
--8<-- "src/kits/two-rows/04-blink-strips.py"
```

Row 1 should flash red with a green pixel 0, then Row 2 flashes blue with
a green pixel 0.

## How It Works

`light_row(strip, color)` is a **function** — a small, named block of code
you can run again just by calling its name. It fills the whole row with
one color, then overwrites pixel 0 with green so you always know which
end is the start.

`clear_row(strip)` turns every pixel in a row off. The main loop calls
`light_row` on one row and `clear_row` on the other, waits with `sleep`,
then swaps which row is lit.

Writing `light_row` once and calling it twice (once for each row) saves
you from copying the same four lines over and over.

## Try It Yourself

1. Change `DELAY` to `0.1` for a fast blink, or `2` for a slow one.
2. Make both rows light up at the same time instead of taking turns.

## Check Your Understanding

1. Why does pixel 0 always turn green, no matter what color the rest of
   the row is?
2. What are the two jobs that `light_row` does, in order?
3. What would you change to make Row 1 glow yellow instead of red?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrating">
    You did it! You just wrote your first reusable function for lighting a
    strip.

## What's Next

Go on to [Lab 10: Simple Patterns](10-simple-patterns-main.md).
