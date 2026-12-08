# Lab 6: Orange and Purple Chase

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Two comets, two colors, one strip — and they fly right through each
    other! This is where we stop moving *one* pixel and start asking a
    question of *every* pixel instead. Let's light this up!

**Program file:** [`06-orange-and-purple-chase.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/06-orange-and-purple-chase.py)

## What you'll learn

- **Decomposition**: solving one pixel at a time instead of the whole strip
  at once
- How to **fade** a color by multiplying it by a fraction
- How `%` (modulo) wraps a comet around the end of the strip
- How to **mix** two colors where they overlap

## What you'll need

- Your Pico wired to the 60-pixel strip
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## The program

An orange comet runs forward along the strip while a purple comet runs
backward, each dragging a fading tail, passing through each other in the
middle.

```python title="06-orange-and-purple-chase.py"
--8<-- "src/kits/halloween-60-button/06-orange-and-purple-chase.py"
```

Run it. Watch for the moment the two comets cross — their tails should blend
together for an instant instead of one blocking the other.

## How it works

### Fading a color with a fraction

```python
def fade(color, amount):
    scale = amount * BRIGHTNESS
    return (int(color[0] * scale), int(color[1] * scale), int(color[2] * scale))
```

`fade` is a **function** — a named block of code you can reuse. Give it a
color and an `amount` from `0.0` (off) to `1.0` (full), and it returns a
dimmer version of that color, already multiplied by `BRIGHTNESS` for safety.
Multiplying every color channel by the same fraction keeps the color the
same, just darker — the way a dimmer switch works.

### One job per pixel, repeated for the tail

```python
for t in range(TAIL_LENGTH):
    amount = 1 - t / TAIL_LENGTH     # the head is brightest, the tail fades out
    orange_index = (position - t) % NUMBER_PIXELS
    purple_index = (NUMBER_PIXELS - 1 - position + t) % NUMBER_PIXELS
    strip[orange_index] = mix(strip[orange_index], fade(orange, amount))
    strip[purple_index] = mix(strip[purple_index], fade(purple, amount))
```

`t` counts how far behind the comet's head a tail pixel is: `0` is the head
itself, and bigger numbers trail further back. `amount` starts at `1` (full
brightness) when `t` is 0, and shrinks toward 0 as `t` grows — that's the
fade. This is **decomposition**: instead of trying to describe the whole
comet in one line, the program answers one small question — "what color is
*this* tail pixel?" — and repeats it for every pixel in the tail.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    `orange_index` counts up from `position`, so the orange comet's tail sits
    *behind* it as it moves forward. `purple_index` counts the opposite way,
    so the purple comet's tail sits behind it as it moves backward. Same math
    idea, mirrored.

### Wrapping around the strip with %

```python
position = (position + 1) % NUMBER_PIXELS
```

`%` (the **modulo** operator) gives you the *remainder* after division. When
`position + 1` reaches `NUMBER_PIXELS`, `% NUMBER_PIXELS` wraps it back to
`0`. That's how the orange comet reappears at the start the instant it would
have run off the end — your strip behaves like a loop, even though it's a
straight line.

### Mixing colors where comets overlap

```python
def mix(color1, color2):
    return (min(color1[0] + color2[0], 255),
            min(color1[1] + color2[1], 255),
            min(color1[2] + color2[2], 255))
```

When the orange and purple comets cross, they can land on the same pixel in
the same step. `mix` adds their colors together, channel by channel, but
`min(..., 255)` stops any channel from going above the maximum a pixel can
show. Without that `min`, the colors could "wrap around" into a wrong,
glitchy color instead of simply looking bright.

## Try it yourself

1. Make the tails longer. Try `TAIL_LENGTH = 15`. How much of the strip do
   the comets cover now?
2. Swap the colors. Try making the "orange" comet red and the "purple" comet
   green.
3. Speed up just one comet. Can you make the orange comet move two steps for
   every one step the purple comet takes? (Hint: you'll need two separate
   position variables.)

## Check your understanding

1. What does the function `fade` do to a color?
2. What does the variable `t` represent inside the `for` loop?
3. Why does `position = (position + 1) % NUMBER_PIXELS` make the comet wrap
   around instead of running off the end?
4. What problem does `mix`'s `min(..., 255)` solve?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    You just built your first real Halloween pattern — and the decomposition
    trick you used here powers almost every pattern still to come.

**What's next:** In [Lab 7: Pumpkin Glow](07-pumpkin-glow.md), you'll make
the whole strip breathe like a jack-o'-lantern.
