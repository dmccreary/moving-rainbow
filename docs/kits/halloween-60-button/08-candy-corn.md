# Lab 8: Candy Corn

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Yellow, orange, and white stripes, sliding along like a candy corn come
    to life! This one leans on two math operators that look small but do a
    lot of work: `//` and `%`. Let's light this up!

**Program file:** [`08-candy-corn.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/08-candy-corn.py)

## What you'll learn

- How a **list** can hold several colors in order
- How `//` (floor division) groups pixels into stripes
- How `%` (modulo) repeats a short list of colors across a long strip
- How adding to an `offset` every step makes stripes appear to slide

## What you'll need

- Your Pico wired to the 60-pixel strip
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## The program

This program paints repeating yellow, orange, and white stripes across the
strip and slides them along, one pixel per step.

```python title="08-candy-corn.py"
--8<-- "src/kits/halloween-60-button/08-candy-corn.py"
```

Run it. You should see bands of yellow, orange, and white sliding steadily
down the strip, repeating the whole way along.

## How it works

### A list of colors

```python
stripes = [yellow, orange, white]
```

A **list** holds several values in one ordered group, written inside square
brackets and separated by commas. `stripes[0]` is `yellow`, `stripes[1]` is
`orange`, and `stripes[2]` is `white`. Lists let a program work with "all of
these colors" as a single thing, instead of three separate variables.

### Floor division groups pixels into bands

```python
stripe = ((i + offset) // STRIPE_WIDTH) % len(stripes)
```

`//` is **floor division** — division that always rounds down to a whole
number. If `STRIPE_WIDTH` is `4`, then pixels `0, 1, 2, 3` all divide down to
`0`, pixels `4, 5, 6, 7` all divide down to `1`, and so on. That's exactly how
you want a stripe to work: several neighboring pixels sharing one color.

### Modulo repeats a short list over a long strip

```python
% len(stripes)
```

There are only 3 colors in `stripes`, but 60 pixels to color. `%
len(stripes)` wraps the growing stripe number back around: `0, 1, 2, 0, 1, 2,
0, 1, 2, ...` forever. `len(stripes)` is `3` — the **length** of the list, the
number of items in it.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    `//` decides *how wide* each stripe is. `%` decides *how many different
    colors* repeat. Change `STRIPE_WIDTH` and the stripes get fatter or
    thinner. Add a fourth color to `stripes` and the repeating pattern gets
    longer, all without touching the stripe math at all.

### Sliding the pattern with an offset

```python
offset = 0
while True:
    for i in range(NUMBER_PIXELS):
        stripe = ((i + offset) // STRIPE_WIDTH) % len(stripes)
        strip[i] = fade(stripes[stripe], 1)
    strip.write()
    sleep(DELAY)
    offset += 1          # move every stripe one pixel for the next step
```

`offset` starts at `0` and grows by `1` every step. Adding `offset` to `i`
before dividing shifts *every* stripe boundary over by the same amount, which
makes the whole striped pattern appear to slide along the strip, one pixel at
a time.

## Try it yourself

1. Change `STRIPE_WIDTH` to `2` for thin stripes, or `10` for fat ones.
2. Add a fourth color to the `stripes` list, like `black = (0, 0, 0)`. What
   happens to the repeating pattern?
3. Make it slide the other way by changing `offset += 1` to `offset -= 1`.

## Check your understanding

1. What does `//` do that's different from regular division (`/`)?
2. Why does `% len(stripes)` keep `stripe` from ever going above `2`?
3. What would happen to the pattern if `offset` never changed?
4. How many colors would a program need to add to make each stripe show a
   rainbow instead of three colors?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    You just used two math tricks — floor division and modulo — to turn a
    short list of colors into an endless sliding pattern.

**What's next:** In [Lab 9: Spooky Sparkle](09-spooky-sparkle.md), you'll
add randomness to the strip for the first time.
