# Lab 10: Simple Patterns

This program gives each row nine gentle patterns to step through. Press a
row's button, and that row — only that row — moves to the next pattern.
The two rows run on their own, so one person can play with each row at
the same time.

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    This one is designed for little hands: every press changes the lights
    right away, nothing flashes too fast, and the lights are never
    completely dark. Let's light this up!

**Program file:** [`10-simple-patterns-main.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/two-rows/10-simple-patterns-main.py)

## What You'll Learn

- Turn a list of **functions** into a list of patterns you can step
  through
- Use a **class** (a blueprint for an object) to keep each row's own
  pattern, step and button state separate
- Add a **debounce** so one press always counts as one press
- Run a program on its own as `main.py`

## What You'll Need

- Your kit wired as shown on the [kit page](index.md#how-the-parts-connect)
- `config.py` saved on the Pico
- Thonny open on your computer

## The Program

Each pattern function draws one step of its animation. The main loop asks
the current pattern to draw, waits a little, and checks the buttons the
whole time.

```python
--8<-- "src/kits/two-rows/10-simple-patterns-main.py"
```

Row 1 starts on solid red and Row 2 starts on solid blue. Press a row's
button to move that row to the next pattern: yellow, green, blue, a
rainbow, a moving rainbow, a bouncing light, a fill-up, and a slow
breathing glow — then back to red.

## How It Works

Every pattern — `all_red`, `rainbow`, `bouncing_light`, and the rest — is a
small function that takes a `step` number and sets the colors for just
that one moment. None of them contain a loop or a `sleep`. That is what
lets the main loop keep checking both buttons very often, so a quick tap
is never missed.

The `Row` class is a blueprint for "everything one row needs to
remember": which strip it uses, which pattern it is showing, how many
steps it has taken, and whether its button was already down last time we
checked. Because each row gets its **own** `Row` object, the two rows
never get mixed up.

`new_press()` is the debounce. It only reports a press at the moment the
button goes from up to down, and it ignores any change that happens
`DEBOUNCE_MS` too soon after the last one. Real buttons "bounce" for a
few milliseconds when you press them, which can look like several quick
presses if you don't guard against it.

## Try It Yourself

1. Change the order of the `PATTERNS` list, or add your own pattern
   function to it.
2. Change `FRAME_MS` to make the animations faster or slower.

## Check Your Understanding

1. Why does no pattern function contain a `sleep()`?
2. What does the `Row` class remember for each row?
3. What problem does `DEBOUNCE_MS` solve?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrating">
    You did it! Each row can now show nine different patterns, all from
    one button.

## What's Next

Go on to [Lab 11: Two Button Modes](11-two-button-main.md).
