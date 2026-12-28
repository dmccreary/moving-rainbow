---
title: "Simon Kit: How the Game Works"
description: "The ideas inside the Simon program: a list as memory, four quarters of a ring, debounced buttons and notes that repeat without a click."
---

# How the Game Works

The whole game is in
[`06-simon-game.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/simon/06-simon-game.py).

## The Pattern Is a List

The game's memory is a Python list. Each round adds one random number from 0 to 3, one for each
corner:

```python
pattern.append(randint(0, 3))
```

`player_turn()` walks down the list and compares each press with the number it expects. It returns
`None` when every step matches, or the color you missed.

!!! mascot-thinking "A List Remembers in Order"
    ![Pixel thinking](../../img/mascot/thinking.png){ class="mascot-admonition-img" }
    A list keeps its items in the order you added them. That is all the box needs to remember a pattern of any length.

## Four Quarters of a Ring

The ring has 24 pixels and there are 4 colors, so each color gets 24 // 4 = 6 pixels. Positions count
clockwise from the top: green is 0 to 5, blue is 6 to 11, yellow is 12 to 17 and red is 18 to 23.
`set_position()` adds `TOP_PIXEL` and takes the remainder with `%`, so a ring mounted at any angle
still works.

## Buttons That Bounce

A button's metal contacts bounce for a few thousandths of a second. `poll()` accepts a change at
once, then ignores that button for 25 ms, so one press counts once.

To notice two buttons held together, `gather_buttons()` collects every button that is down before
they are all let go.

## Notes Without Clicks

The speaker gets 16,000 numbers each second. A `Note` works out about 20 ms of sine wave ahead of
time, holding a **whole number** of waves. The end then joins the start smoothly, and the piece can
repeat for as long as you hold the button. A second copy fades in and a third fades out.

## Try It Yourself

1. Give each color a different note in `FREQUENCIES`.
2. Add your own praise: put a new name in `PRAISE`, record it, and add it to the two scripts in `tools`.
3. Make the pattern speed up sooner by changing `on_ms` in `play_pattern()`.
4. Challenge: add a mode where you repeat the pattern **backwards**.
