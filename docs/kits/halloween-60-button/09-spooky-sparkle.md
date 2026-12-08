# Lab 9: Spooky Sparkle

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Random sparks of orange and purple, flashing and fading like a witch's
    wand just went off! This is the first pattern in the kit where the Pico
    makes its own choices. Let's light this up!

**Program file:** [`09-spooky-sparkle.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/09-spooky-sparkle.py)

## What you'll learn

- How `randint` picks a random whole number
- How to **read back** a pixel's current color and fade it a little every step
- How multiplying by a fraction smaller than 1, repeated many times, fades a
  color smoothly toward black
- How "flipping a coin" in code picks between two choices

## What you'll need

- Your Pico wired to the 60-pixel strip
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## The program

This program lights a few random pixels every step, in orange or purple, and
lets every pixel on the strip fade out a little more each time.

```python title="09-spooky-sparkle.py"
--8<-- "src/kits/halloween-60-button/09-spooky-sparkle.py"
```

Run it. You should see small orange and purple sparks flash into existence at
random spots and fade away, while new ones keep appearing.

## How it works

### Reading a pixel's own color back

```python
for i in range(NUMBER_PIXELS):
    r, g, b = strip[i]
    strip[i] = (int(r * FADE_SPEED), int(g * FADE_SPEED), int(b * FADE_SPEED))
```

Every earlier pattern in this kit only ever *set* pixel colors. This one also
*reads* them. `r, g, b = strip[i]` is called **unpacking** — it pulls the
three numbers out of the color tuple at `strip[i]` and gives each one its own
name. Multiplying each one by `FADE_SPEED` (0.85) and setting the pixel back
makes every pixel keep 85% of whatever color it already had.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    Multiplying by `0.85` once barely changes a bright color. But doing it
    *again and again*, once every step, shrinks the color fast at first and
    more slowly as it gets dim — the same curve a real spark follows as it
    cools and fades.

### Picking a random spot

```python
place = randint(0, NUMBER_PIXELS - 1)
```

`randint(0, NUMBER_PIXELS - 1)` returns a random whole number from `0` up to
and including `NUMBER_PIXELS - 1` — any valid pixel position on the strip.
Unlike `range`, `randint`'s upper bound *is* included, which is why the
program subtracts 1: the highest valid pixel number is `NUMBER_PIXELS - 1`,
not `NUMBER_PIXELS`.

### Flipping a coin for the color

```python
if randint(0, 1) == 0:      # flip a coin to pick the color
    strip[place] = fade(orange, 1)
else:
    strip[place] = fade(purple, 1)
```

`randint(0, 1)` returns either `0` or `1`, each equally likely — a coin flip
in code. The `if`/`else` turns that coin flip into a choice between two
colors.

### Fade first, then spark

```python
while True:
    # step 1: fade every pixel a little
    for i in range(NUMBER_PIXELS):
        ...
    # step 2: light a few new sparks in random places
    for n in range(NEW_SPARKS):
        ...
    strip.write()
    sleep(DELAY)
```

Each trip through the loop does two jobs in order: first every existing spark
fades a little, *then* a few new sparks appear. Doing the fade first keeps old
sparks from looking frozen in place while new ones pop up around them.

## Try it yourself

1. Change `NEW_SPARKS` to `5`. Does the strip look busier, or just
   cluttered?
2. Change `FADE_SPEED` to `0.6`. Do the sparks fade faster or slower now?
3. Add a third color to the coin flip using `randint(0, 2)` instead of
   `randint(0, 1)`, with a new `elif` branch.

## Check your understanding

1. What does `r, g, b = strip[i]` do?
2. Why does multiplying a color by `0.85` many times in a row make it fade
   out smoothly?
3. Why does `randint(0, NUMBER_PIXELS - 1)` subtract 1, while
   `range(NUMBER_PIXELS)` does not need to?
4. What would happen to the pattern if the fading step were removed?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    Your strip just made its own random choices for the first time. Sparks,
    chance, and a smooth fade — a real witch's-wand effect.

**What's next:** In [Lab 10: Ghost Drift](10-ghost-drift.md), you'll send a
single ghost floating up and down the strip.
