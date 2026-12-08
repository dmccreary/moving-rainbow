# Lab 15: Jack-o'-Lantern Fire

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    A real flickering flame, climbing and dancing like the candle inside a
    jack-o'-lantern! This is a famous LED algorithm, and now it's yours.
    Let's light this up!

**Program file:** [`15-jack-o-lantern-fire.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/15-jack-o-lantern-fire.py)

## What you'll learn

- How a list of **heat** values can model something that doesn't look like a
  "position" at all
- How cooling, drifting, and sparking combine into one believable flame
- How to turn a single number into a smooth gradient of colors
- How `[0] * NUMBER_PIXELS` quickly builds a list full of zeros

## What you'll need

- Your Pico wired to the 60-pixel strip
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## The program

This program models fire using a "heat" value for every pixel: heat cools,
drifts upward, and sparks back to life near the bottom, then gets turned into
a fire color.

```python title="15-jack-o-lantern-fire.py"
--8<-- "src/kits/halloween-60-button/15-jack-o-lantern-fire.py"
```

Run it. You should see a flickering flame climbing the strip from pixel 0,
glowing red at the base and yellow at its hottest points.

### Building a list full of zeros

```python
heat = [0] * NUMBER_PIXELS   # a list with one heat number for every pixel
```

`[0] * NUMBER_PIXELS` is a quick way to build a list of 60 zeros, one for
every pixel, without writing a `for` loop. Every pixel's heat starts at `0` —
completely cold.

## How it works

This fire algorithm does four things, in order, every single step.

### Step 1: everything cools down a little

```python
for i in range(NUMBER_PIXELS):
    cooldown = randint(0, (COOLING * 10) // NUMBER_PIXELS + 2)
    heat[i] = max(0, heat[i] - cooldown)
```

Every pixel's heat drops by a small random amount. `max(0, ...)` makes sure
heat never goes below `0` — there's no such thing as "negative heat" here.

### Step 2: heat drifts upward

```python
for i in range(NUMBER_PIXELS - 1, 1, -1):
    heat[i] = (heat[i - 1] + heat[i - 2] * 2) // 3
```

This loop walks **backward**, from the end of the strip toward the start
(`range(NUMBER_PIXELS - 1, 1, -1)` counts down). Each pixel's new heat is a
blend of the heat of the *two pixels behind it* — mostly the one right behind,
plus a little from the one after that. Walking backward matters here: if the
loop went forward, each pixel would read a value that had *already* been
updated this step, and the heat would drift up the strip all in one step
instead of gradually, one pixel at a time.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    This "average with your neighbors" trick is called **diffusion** — it's
    how heat actually spreads in the real world, and it's also how
    [Lab 16](16-lightning-storm.md)'s storm clouds get their soft, rolling
    look.

### Step 3: new sparks near the bottom

```python
if randint(0, 255) < SPARKING:
    spot = randint(0, 6)
    heat[spot] = min(255, heat[spot] + randint(160, 255))
```

Every step has a chance — controlled by `SPARKING`, out of 255 — of lighting
a brand new spark near the bottom of the strip. `min(255, ...)` caps the heat
at 255, the hottest a pixel can get.

### Step 4: heat becomes color

```python
def heat_to_color(t):
    if t < 85:
        return (t * 3, 0, 0)
    elif t < 170:
        return (255, (t - 85) * 2, 0)
    else:
        return (255, 170 + (t - 170), (t - 170) // 2)
```

`heat_to_color` takes one heat number from 0 to 255 and returns a fire color:
black fading to red for the coolest third, red brightening to orange for the
middle third, and orange brightening to yellow for the hottest third. Three
`if`/`elif`/`else` branches, each covering one third of the range, build a
smooth-looking gradient out of simple math.

## Try it yourself

1. Change `COOLING` to `100`. Do the flames get shorter or taller?
2. Change `SPARKING` to `200`. Does the fire look busier, calmer, or about
   the same?
3. Try changing `heat_to_color` to shift toward green and blue instead of
   red and yellow, for a "witch fire" effect.

## Check your understanding

1. Why does `heat` start as a list of zeros instead of random numbers?
2. Why does the drifting loop (step 2) count backward instead of forward?
3. What does `SPARKING` control, and what are its smallest and largest
   possible values?
4. How many color zones does `heat_to_color` divide the heat range into?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    You just built one of the most famous LED effects there is — real
    flickering fire, out of cooling, drifting, and sparking.

**What's next:** In [Lab 16: Lightning Storm](16-lightning-storm.md), you'll
build a state machine that controls calm skies, flashes, and an afterglow.
