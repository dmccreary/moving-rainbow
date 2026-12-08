# Lab 10: Ghost Drift

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    A pale, cold ghost drifts down your costume and floats right back — no
    rush, no hurry, just a slow haunting glide. Let's light this up!

**Program file:** [`10-ghost-drift.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/10-ghost-drift.py)

## What you'll need

- Your Pico wired to the 60-pixel strip
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## What you'll learn

- How a `direction` variable of `1` or `-1` controls which way something
  moves
- How to check that a pixel index is still **in bounds** before using it
- How squaring a fraction changes the shape of a fade
- Why a straight strip needs to "bounce" instead of wrap around

## The program

A pale ghost with a fading tail drifts down the strip, turns around when it
reaches the end, and drifts back.

```python title="10-ghost-drift.py"
--8<-- "src/kits/halloween-60-button/10-ghost-drift.py"
```

Run it. A soft blue-white glow should drift slowly from one end of the strip
to the other, then reverse and drift back, forever.

## How it works

### One variable that means two directions

```python
direction = 1            # 1 means down the strip, -1 means back up
```

Instead of writing separate code for "moving forward" and "moving backward,"
this program keeps one variable, `direction`, that is either `1` or `-1`.
Anywhere the program needs to move or measure in the direction of travel, it
multiplies by `direction` — and the same line of code works for both
directions.

### Checking that an index is still on the strip

```python
index = position - t * direction
if 0 <= index < NUMBER_PIXELS:
    amount = (1 - t / TAIL_LENGTH) ** 2
    strip[index] = fade(ghost, amount)
```

As the tail stretches out behind the ghost's head, some tail pixels could
land *before* pixel 0 or *past* the last pixel — positions that don't exist
on the strip. `if 0 <= index < NUMBER_PIXELS:` is a **range check**: it only
sets the pixel's color when `index` is a real, valid position. Skipping the
rest avoids a crash and keeps the tail from wrapping around by accident.

### Squaring a fraction changes its shape

```python
amount = (1 - t / TAIL_LENGTH) ** 2   # squaring makes the tail fade faster
```

`** 2` means "raised to the power of 2," or squared. A fraction less than 1
gets *smaller* when you square it — `0.5` squared is `0.25`, and `0.2`
squared is only `0.04`. Squaring the fade amount makes the tail stay bright
near the head and then fall off quickly, instead of fading in a straight
line. Small changes like this give each pattern its own personality, even
when the overall structure — a moving head with a fading tail — is the same
one from [Lab 6](06-orange-and-purple-chase.md).

### Bouncing instead of wrapping

```python
position += direction
# turn around when the ghost reaches either end
if position == NUMBER_PIXELS - 1 or position == 0:
    direction = -direction
```

[Lab 6](06-orange-and-purple-chase.md) used `%` to make comets wrap around a
loop. A ghost drifting down a cape or a sleeve doesn't loop back to the start
— it reaches the end and comes back. Flipping the sign of `direction` (`1`
becomes `-1`, and `-1` becomes `1`) sends the ghost the other way, without
needing to rewrite any of the movement code.

## Try it yourself

1. Change `TAIL_LENGTH` to `20`. At what length does the tail start to look
   like it covers almost the whole strip?
2. Change the fade's exponent from `** 2` to `** 3`. Does the tail look
   shorter or longer now?
3. Change `ghost`'s color to a sickly green, like `(140, 255, 150)`.

## Check your understanding

1. What do the two possible values of `direction` mean?
2. Why does the program check `0 <= index < NUMBER_PIXELS` before setting a
   pixel?
3. What does squaring a fraction between 0 and 1 do to its value?
4. Why does this program flip `direction` instead of using `%` like
   Lab 6 did?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    Your ghost knows how to turn around at the end of a straight strip — a
    trick you'll see again in several patterns still to come.

**What's next:** In [Lab 11: Monster Eyes](11-monster-eyes.md), you'll give
several pairs of eyes their own independent blink schedules.
