# Lab 12: Blood Drip

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Drip... drip... drip... A drop of "blood" forms, falls faster and faster,
    and lands in a pool that fills up and drains away. This one borrows a
    real idea from physics class. Let's light this up!

**Program file:** [`12-blood-drip.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/12-blood-drip.py)

## What you'll learn

- How a **float** (a number with a decimal point) can track a smoothly
  changing position
- How adding a little **speed** every step, and a little **gravity** to that
  speed, makes something accelerate
- How one program can have three clear parts that run one after another
- How a growing and shrinking "pool" is just a number that counts up and down

## What you'll need

- Your Pico wired to the 60-pixel strip
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## The program

A drop forms at the top of the strip, falls faster and faster, and lands in a
pool at the bottom that fills up over several drops and then drains away.

```python title="12-blood-drip.py"
--8<-- "src/kits/halloween-60-button/12-blood-drip.py"
```

Run it. Watch a drop grow at pixel 0, then fall — slowly at first, then
faster — until it lands at the far end. After several drops, the pool should
drain away and start filling again.

## How it works

### A float tracks a position between whole pixels

```python
position = 0.0
speed = 0.0
```

Every earlier pattern in this kit tracked a pixel's position as a whole
number. This one uses `0.0` instead of `0` — a **float**, a number with a
decimal point. A falling drop's position needs to change by small, growing
amounts each step (not always a clean whole pixel), so the program tracks it
precisely as a float and only rounds it to a whole pixel number right before
drawing it.

### Gravity: speed that grows every step

```python
while position < bottom:
    speed += GRAVITY                 # gravity speeds the drop up
    position += speed
```

`speed` starts at `0.0` and grows by `GRAVITY` (a small number) every step.
`position` then grows by the *current* `speed`. Because `speed` keeps
increasing, `position` grows more and more each step — the drop covers more
distance per step as it falls, exactly like a real object speeding up as it
drops.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    This is the same idea real games use to make anything fall realistically:
    keep a `speed`, add a small constant (`GRAVITY`) to it every step, and add
    the result to `position`. Two lines of code, and the drop *feels* like it
    has weight.

### Rounding a float down to a real pixel

```python
head = min(int(position), bottom)
strip[head] = fade(red, 1)
```

`int(position)` rounds the float `position` down to a whole number, so it can
be used as a pixel index. `min(..., bottom)` makes sure the drop never tries
to light a pixel past the top of the pool, even if a big jump in `speed`
would have pushed `position` beyond it.

### Three parts, one after another

```python
while True:
    # part 1: the drop slowly forms at the top
    for step in range(GROW_STEPS):
        ...
    # part 2: the drop falls, speeding up as it goes
    position = 0.0
    speed = 0.0
    while position < bottom:
        ...
    # part 3: the drop joins the pool
    pool += 1
    if pool > POOL_MAX:
        ...
```

Instead of one loop doing everything, this program reads top to bottom like a
short story: grow, fall, land. Each part is its own small loop, and the
`while True:` on the outside just means "tell that whole story again."

### A pool that fills and drains

```python
pool += 1
if pool > POOL_MAX:
    # the pool drains away one pixel at a time
    while pool > 0:
        pool -= 1
        strip[NUMBER_PIXELS - 1 - pool] = (0, 0, 0)
        strip.write()
        sleep(DELAY * 3)
```

`pool` is just a number: how many pixels deep the puddle at the end of the
strip is. Every landed drop adds 1. Once it passes `POOL_MAX`, a `while` loop
counts it back down to 0, turning off one pixel of the pool each time, so it
can start filling again.

## Try it yourself

1. Change `GRAVITY` to `0.08`. Does the drop reach the bottom faster or
   slower?
2. Change `POOL_MAX` to `5`. Does the pool drain more often now?
3. Change `red`/`dark_red` to green and dark green for a "slime drip"
   instead.

## Check your understanding

1. Why does this program use `0.0` instead of `0` for `position` and `speed`?
2. What does adding `GRAVITY` to `speed` every step accomplish?
3. What does `min(int(position), bottom)` protect against?
4. What are the three parts of the drip, in order?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    You just built a tiny physics model — speed, gravity, and a position that
    changes smoothly. Real game engines use this exact idea.

**What's next:** In [Lab 13: Bat Swarm](13-bat-swarm.md), you'll give a whole
swarm of bats their own independent speeds.
