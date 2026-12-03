# Lab 3: Rotary Color

Each knob sets one color channel for the whole strip: Knob 1 sets **red**
and Knob 2 sets **green**. Turning a knob clockwise lowers that channel,
and counterclockwise raises it. Blue stays off in this lab.

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    A knob feels simple to turn, but the chip has to do clever detective
    work to read it cleanly. Let's teach it that trick!

**Program file:** [`03-rotary-color.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/two-knobs-and-button/03-rotary-color.py)

## What You'll Learn

- How a rotary encoder's **A** and **B** pins report a turn and its
  direction
- Why a knob's reading can skip around, and how **software debouncing**
  fixes it
- Store two values — red and green — in variables the knobs both change
- Scale a color down with `BRIGHTNESS` so it is comfortable to look at

## What You'll Need

- Your kit wired as shown on the [kit page](index.md#how-the-parts-connect)
- `config.py` saved on the Pico
- Thonny open on your computer

## The Program

Turning Knob 1 changes `red`, and turning Knob 2 changes `green`. Both
values are clamped between 0 and 255, and the strip updates the instant
either one changes.

```python
--8<-- "src/kits/two-knobs-and-button/03-rotary-color.py"
```

Turn Knob 1 and the strip fades toward red. Turn Knob 2 and it fades
toward green. Turn both, and you get shades in between — but never blue.

## How It Works

Inside a rotary encoder are two tiny switches, **A** and **B**. As you
turn the knob, each one flips on and off, but not at exactly the same
moment — one always changes a little before the other. That tiny gap in
timing is how the code tells clockwise from counterclockwise: it watches
pin A for the moment it falls to 0, then checks whether pin B matches.

A cheap knob does not switch cleanly. As it turns, its contacts chatter —
flipping open and closed a few times — before settling. Reading pin A the
instant it changes can catch that chatter and report a click that never
really happened, or get the direction wrong. `read_knob()` fixes this with
**software debouncing**: after it first sees pin A change, it waits a few
milliseconds (`DEBOUNCE_MS`) for the chatter to stop, then checks pin A
again before it believes the click.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    Debouncing shows up everywhere a button or a switch meets code — not
    just knobs. Any time two readings a few milliseconds apart disagree,
    there's a good chance it's chatter, not a real change.

## Try It Yourself

1. Change `STEP` to `1` for very fine control, or `32` for big jumps.
2. Swap which branch adds and which one subtracts, so clockwise raises a
   channel instead of lowering it.
3. Raise `DEBOUNCE_MS` if a knob's reading still skips around; lower it if
   turning feels sluggish.

## Check Your Understanding

1. What two things does a rotary encoder's A and B pins tell the code?
2. Why can reading pin A the instant it changes give the wrong answer?
3. What does `read_knob()` do between seeing pin A change and trusting
   the click?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrating">
    You did it! You can now read a knob cleanly — a skill every lab after
    this one depends on.

## What's Next

Go on to [Lab 4: Color Wheel and Moving Pixel](04-wheel-move.md).
