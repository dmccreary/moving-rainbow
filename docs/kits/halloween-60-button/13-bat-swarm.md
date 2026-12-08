# Lab 13: Bat Swarm

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    A whole swarm of purple bats, each flying at its own speed, some forward
    and some backward, all against a dim moonlit sky! Let's light this up!

**Program file:** [`13-bat-swarm.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/13-bat-swarm.py)

## What you'll learn

- How two lists that line up by position can track many objects at once
- How a **negative speed** can mean "moving backward"
- How `%` (modulo) can wrap a *float* position, not just a whole number
- How counting a shared `flap` variable can make several things flicker
  together, without each one needing its own timer

## What you'll need

- Your Pico wired to the 60-pixel strip
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## The program

Several purple bats fly along the strip, each at its own speed and
direction, against a dim moonlit background.

```python title="13-bat-swarm.py"
--8<-- "src/kits/halloween-60-button/13-bat-swarm.py"
```

Run it. You should see a handful of dim purple bats drifting along the strip
at different speeds, some moving one way and some the other, flickering as
they fly.

## How it works

### Two lists, lined up by position

```python
positions = []
speeds = []
for b in range(NUMBER_OF_BATS):
    positions.append(randint(0, NUMBER_PIXELS - 1))
    speed = randint(10, 40) / 100
    if randint(0, 1) == 0:
        speed = -speed
    speeds.append(speed)
```

This program tracks each bat using **two separate lists** instead of one list
of lists like [Lab 11](11-monster-eyes.md) used. `positions[3]` and
`speeds[3]` both describe the *same* bat — bat number 3 — because they were
both built up, one item at a time, in the exact same `for` loop. Keeping
related lists the same length and in the same order is a common pattern:
simpler to read than a list of lists, as long as you're careful to keep every
list in step with the others.

### A speed that can be negative

```python
speed = randint(10, 40) / 100
if randint(0, 1) == 0:
    speed = -speed
```

Dividing a random whole number by `100` makes a random speed between `0.10`
and `0.40` pixels per step. Flipping its sign with `speed = -speed` about
half the time means roughly half the bats fly one way along the strip, and
the rest fly the other way — all using the exact same movement code.

### Wrapping a float position with modulo

```python
positions[b] = (positions[b] + speeds[b]) % NUMBER_PIXELS
index = int(positions[b])
```

`%` works on floats too, not just whole numbers. Adding a (possibly negative)
`speeds[b]` to `positions[b]` and wrapping with `% NUMBER_PIXELS` keeps every
bat's position between `0` and `NUMBER_PIXELS`, looping a bat back in at the
*other* end the moment it would fly off the strip — even when its speed is
negative. `int(positions[b])` rounds that float down to a real pixel number
for drawing.

### A flap without a timer of its own

```python
flap = 0
while True:
    ...
    flap += 1
    for b in range(NUMBER_OF_BATS):
        ...
        if (flap + b) % 6 < 3:
            strip[index] = fade(bat_color, 1)
        else:
            strip[index] = fade(bat_color, 0.4)
```

`flap` counts up by 1 every step, shared by every bat. Adding `b` (the bat's
own number) before taking `% 6` offsets each bat's flicker pattern slightly,
so all six bats don't brighten and dim in perfect unison — they flutter
slightly out of sync with each other, the way a real group of bats would.

## Try it yourself

1. Change `NUMBER_OF_BATS` to `12`. Does the sky start to feel crowded?
2. Change the speed range from `randint(10, 40)` to `randint(5, 15)` for a
   slower, lazier swarm.
3. Give the bats a second color option, chosen randomly, the way
   [Lab 11](11-monster-eyes.md#building-a-list-of-eyes-once-before-the-show-starts)
   picked random eye colors.

## Check your understanding

1. Why does this program use two separate lists instead of one list of
   lists?
2. What does a negative value in `speeds` mean for a bat's movement?
3. Why does `% NUMBER_PIXELS` work correctly even when `speeds[b]` is
   negative?
4. What does adding `b` before `% 6` accomplish for the flapping effect?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    A whole swarm, each bat with a mind of its own, all built from two
    short lists and one loop. That's a lot of life from a little code.

**What's next:** In [Lab 14: Cauldron Bubbles](14-cauldron-bubbles.md),
you'll manage a list that grows and shrinks as bubbles are born and pop.
