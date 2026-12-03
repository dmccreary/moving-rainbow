# Lab 4: Color Wheel and Moving Pixel

Knob 1 picks a color from the color wheel — red, orange, yellow, green,
blue, purple, and back to red — going all the way around in exactly one
full turn. Knob 2 moves a single lit pixel of that color along the strip;
every other pixel stays off.

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    One knob for color, one knob for position — together they turn this
    strip into a tiny color-and-position dial. Let's light this up!

**Program file:** [`04-wheel-move.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/two-knobs-and-button/04-wheel-move.py)

## What You'll Learn

- Turn a knob's clicks into a color using a **color wheel** function
- Make one full turn of a knob always cover a value's whole range, no
  matter how big that range is
- Move a single lit pixel along a strip while clearing the rest

## What You'll Need

- Your kit wired as shown on the [kit page](index.md#how-the-parts-connect)
- `config.py` saved on the Pico
- Thonny open on your computer

## The Program

Knob 1 changes `hue`, which `color_wheel()` turns into a color. Knob 2
changes `position`, which says which single pixel is lit.

```python
--8<-- "src/kits/two-knobs-and-button/04-wheel-move.py"
```

Turn Knob 1 and the lit pixel's color cycles through the rainbow. Turn
Knob 2 and that same colored pixel slides along the strip, wrapping
around at the ends.

## How It Works

`color_wheel(pos)` takes a number from 0 to 255 and returns a color — the
same trick used across this whole project. As `pos` rises, the color
slides from red to green to blue and back to red again.

This kit's knobs have 20 click positions (called **detents**) in one full
turn. If Knob 1 simply added a fixed amount to `hue` on every click, one
full turn might only cover part of the wheel — or go around more than
once. Instead, `knob1_click` counts from 0 to 19, and
`click_to_hue()` stretches that small range out to the wheel's full 0–255
range:

```python
def click_to_hue(click):
    return (click * 256) // CLICKS_PER_TURN
```

That one line is why turning Knob 1 **exactly once** always takes you all
the way around the color wheel, no matter what color you started on.

Knob 2's `position` works differently: it just adds or subtracts 1 each
click and wraps around with `% NUMBER_PIXELS`, since a pixel's position is
already a small, exact range.

## Try It Yourself

1. Change `CLICKS_PER_TURN` to `10` and see how much farther one click
   moves you around the wheel.
2. Make Knob 2 move the lit pixel by 2 positions per click instead of 1.

## Check Your Understanding

1. Why can't Knob 1 just add a fixed step to `hue` on every click?
2. What does `click_to_hue()` do with the number it's given?
3. Why doesn't Knob 2's position need the same kind of stretching?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrating">
    You did it! One knob now picks any color, and the other knob puts it
    exactly where you want it.

## What's Next

Go on to [Lab 7: Button Test](07-button-test.md).
