# Lab 11: Two Button Modes

This is the kit's full light show: almost thirty patterns in each row,
and now the two buttons work together instead of each belonging to one
row. The **top** button moves to the next mode. The **bottom** button
changes a setting of whichever mode you're in, like its speed or its
brightness.

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    This is it, the big one! Every idea from the earlier labs comes
    together here — buttons, functions, and a program that remembers
    exactly where it is. Let's light this up!

**Program file:** [`11-two-button-main.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/two-rows/11-two-button-main.py)

## What You'll Learn

- Give two buttons two **different** jobs instead of one job each
- Build a long list of modes that starts simple and slowly adds more
- Let a setting (speed or brightness) carry over when you change modes
- Run a program on its own as `main.py`

## What You'll Need

- Your kit wired as shown on the [kit page](index.md#how-the-parts-connect)
- `config.py` saved on the Pico
- Thonny open on your computer, or `upload-code.sh` to copy everything at
  once

## The Program

The top button steps through the mode list. The bottom button changes a
setting for the mode you're in, and a new mode always starts at its
slowest or dimmest setting.

```python
--8<-- "src/kits/two-rows/11-two-button-main.py"
```

## The Modes

| Modes | What you see | The bottom button changes |
|-------|--------------|----------------------------|
| 0 | A single blinking pixel | Speed (slow, medium, fast) |
| 1 – 6 | A dot that moves up Row 1 and down Row 2, one color per mode | Speed |
| 7 – 15 | The nine patterns from [Lab 10](10-simple-patterns-main.md), on both rows | Brightness |
| 16 – 22 | A comet with a fading tail, one color per mode | Speed |
| 23 | Candle flicker | Brightness (with extra dim steps) |
| 24 | Random colors | Brightness |
| 25 | White sparkles | Brightness |
| 26 | Running lights | Brightness |
| 27 | Larson scanner | Brightness |
| 28 | A rainbow that flows up Row 1 and down Row 2 | Brightness |

After mode 28, the top button goes back to mode 0.

## How It Works

Giving the two buttons different jobs — one picks the mode, the other
changes a setting — means a single extra button can control dozens of
patterns instead of just stepping through them one at a time.

A setting like speed or brightness is stored in a variable that **stays
the same** when you move between modes that use it. Only a brand new mode
resets back to its slowest or dimmest step, so you are not stuck turning
the dial all the way up again every single time.

Both buttons are read with the same kind of debounce you saw in
[Lab 10](10-simple-patterns-main.md): a press only counts once it has been
at least `DEBOUNCE_MS` since the last change, which keeps a real button's
bounce from looking like several presses.

## Try It Yourself

1. Add your own color to one of the comet modes (16 – 22).
2. Change how many brightness or speed steps the bottom button has.

## Check Your Understanding

1. What is the difference between the top button's job and the bottom
   button's job?
2. Why does a brand new mode always start at its slowest or dimmest
   setting instead of remembering the last mode's setting?
3. Name one mode that uses speed and one that uses brightness.

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrating">
    You built a whole two-row light show with just two buttons. That's a
    lot of glow for two pins!

## What's Next

Make the kit your own: change a color, add a pattern, or go back to the
[kit page](index.md).
