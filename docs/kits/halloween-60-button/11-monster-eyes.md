# Lab 11: Monster Eyes

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Several pairs of glowing eyes, hiding along your strip, each blinking on
    its *own* schedule — like a whole den of monsters watching from the dark.
    Let's light this up!

**Program file:** [`11-monster-eyes.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/11-monster-eyes.py)

## What you'll learn

- How a **list of lists** can hold several independent objects, each with
  its own data
- How to build that list with a `for` loop, before the main loop starts
- How `ticks_ms()` and `ticks_diff()` let several things keep their own time,
  all without a single `sleep()` blocking the others
- How changing one item inside a list updates it for every future pass

## What you'll need

- Your Pico wired to the 60-pixel strip
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## The program

This program scatters several pairs of eyes along the strip. Each pair picks
its own random moment to blink, so they never all blink together.

```python title="11-monster-eyes.py"
--8<-- "src/kits/halloween-60-button/11-monster-eyes.py"
```

Run it. You should see several pairs of colored eyes glowing along the strip,
each one blinking dark for a moment at its own random time.

## How it works

### Building a list of eyes, once, before the show starts

```python
eyes = []                # each pair is a list: [first pixel, color, next blink time]
for start in range(2, NUMBER_PIXELS - 1, EYE_SPACING):
    color = eye_colors[randint(0, len(eye_colors) - 1)]
    eyes.append([start, color, ticks_ms() + randint(500, 4000)])
```

This `for` loop runs **once**, before the `while True:` loop begins. It walks
down the strip every `EYE_SPACING` pixels and builds one eye pair for each
spot: a starting pixel, a random color, and a random first blink time. Each
pair is stored as its own small list, and all those small lists live inside
the big list `eyes`. Setting this up once, rather than every step, keeps each
monster's position and color fixed for as long as the costume runs.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    `eyes` is a **list of lists** — a list where each item is itself a small
    list of three things. That's a natural way to keep several related values
    (a position, a color, and a blink time) bundled together as "one eye,"
    while still letting you have as many eyes as will fit on the strip.

### Keeping time without sleep

```python
now = ticks_ms()
for pair in eyes:
    start, color, blink_at = pair
    time_left = ticks_diff(blink_at, now)
    if time_left > 0:
        # not time to blink yet: eyes open
        strip[start] = fade(color, 1)
        strip[start + 1] = fade(color, 1)
    elif time_left < -BLINK_TIME:
        # the blink is over: pick a new random time for the next blink
        pair[2] = now + randint(1000, 5000)
```

Every eye pair remembers its *own* `blink_at` time, in milliseconds.
`ticks_diff(blink_at, now)` tells you how much time is left until that pair's
next blink. If there's still time left, the eyes stay open. Once that time
has passed by more than `BLINK_TIME` (the length of a blink), the pair picks
a brand new random time for its *next* blink. Because every pair keeps its
own clock, they blink independently — no `sleep()` call ever pauses the whole
program waiting for one eye.

### Changing one eye's data in place

```python
pair[2] = now + randint(1000, 5000)
```

`pair` is one of the small three-item lists inside `eyes`. `pair[2]` is its
third item — the blink time. Setting `pair[2]` to a new value updates that
exact entry inside the big `eyes` list, so the next time the `for` loop
reaches this pair, it sees the fresh blink time instead of the old one.

## Try it yourself

1. Change `EYE_SPACING` to `6` for more, closer-together eyes, or `20` for
   fewer, farther-apart ones.
2. Change `BLINK_TIME` to `400`. Do the blinks look slower and more obvious,
   or quicker and sneakier?
3. Add a new color to `eye_colors`, like a ghostly white: `(255, 255, 255)`.

## Check your understanding

1. Why does the `for` loop that builds `eyes` run only once, instead of every
   step?
2. What three pieces of information does each eye pair remember?
3. What does `ticks_diff(blink_at, now)` tell the program?
4. Why don't all the eyes blink at the same time?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    You just built several independent little "creatures" that each keep
    their own clock — a trick real games and apps use all the time.

**What's next:** In [Lab 12: Blood Drip](12-blood-drip.md), you'll build a
drop of "blood" that grows, falls, and pools using a tiny physics model.
