# Lab 20: The Main Template

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    This is the big one. Every pattern you've built — the chase, the ghost,
    the bats, the fire, the storm — all living in one program, switched by a
    single press of your one button. Let's light this up!

**Program file:** [`20-main-template.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/20-main-template.py)

## What you'll learn

- How a list of **functions** can act like a menu of light shows
- How one `draw` function per pattern, each handling just one step, lets a
  single main loop run any of them
- How an **interrupt** reacts to a button press instantly, without the main
  loop ever having to stop and check
- How a **debounce** check tells a single real press apart from the tiny
  bounce of a mechanical switch
- How to combine a self-running "auto" mode with manual control from one
  button

## What you'll need

- Your whole kit: the Pico, the 60-pixel strip, and the button, wired as
  shown in the [kit's wiring diagram](index.md#how-the-parts-connect)
- Every program this kit needs is this *one* file plus `config.py` — you
  don't need the separate Lab 6-16 files on the Pico to run this
- Ideas from every earlier lab, especially [Lab 6](06-orange-and-purple-chase.md),
  [Lab 11](11-monster-eyes.md), and [Lab 16](16-lightning-storm.md)
- Thonny open and connected to your Pico

## The program

This program holds all eleven patterns from Labs 6 through 16, plus an auto
mode that cycles through them on its own. One press of the button moves to
the next mode; after the last one, it wraps back around to auto mode.

```python title="20-main-template.py"
--8<-- "src/kits/halloween-60-button/20-main-template.py"
```

Run it. You should see **Mode 0 - auto** in the Shell, with the strip
changing to a new pattern every 10 seconds. Press the button, and the Shell
should print the new mode's name right away, with the strip switching
instantly.

## How it works

### One "draw" function per pattern

Every pattern you've already learned — `draw_chase`, `draw_pumpkin_glow`,
`draw_fire`, and the rest — appears again in this program, almost exactly as
you saw it in its own lab. The only real difference is that each one is
written as a function that draws **one step** and then returns, instead of
containing its own `while True:` loop. That one change is what makes it
possible for a single main loop, lower in the file, to run *any* of them.

### A list that's also a menu

```python title="20-main-template.py (lines 262-274)"
--8<-- "src/kits/halloween-60-button/20-main-template.py:262:274"
```

`patterns` is a list where each item is a **tuple** of three things: a name
to print, the `draw` function for that pattern, and the delay between its
steps. Because Python lets you store a function inside a list just like a
number or a string, `patterns[3]` holds everything the main loop needs to
know to run pattern 3 — without a giant `if`/`elif` chain naming every
pattern by hand.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    Want to add your own pattern? Write a `draw_my_pattern(step)` function
    like the others, then add one line to `patterns`:
    `("my pattern", draw_my_pattern, 0.03)`. The rest of the program — mode
    switching, the button, the auto timer — doesn't need to change at all.

### Reacting to a button press instantly

```python title="20-main-template.py (lines 280-294)"
--8<-- "src/kits/halloween-60-button/20-main-template.py:280:294"
```

`button.irq(trigger=Pin.IRQ_FALLING, handler=button_pressed)` sets up an
**interrupt**: a way for the chip to pause whatever it's doing the instant the
button pin falls from `1` to `0`, run `button_pressed`, and then pick back up
where it left off. This is different from
[Lab 5](05-button-test.md#reading-and-reacting), where the main loop had to
keep *asking* "is the button down yet?" With an interrupt, a press can never
be missed between checks — the chip notices it the moment it happens.

### Debounce: telling one press from a dozen

```python
if ticks_diff(now, last_press) > DEBOUNCE_MS:
    mode = (mode + 1) % MODE_COUNT      # % goes back to 0 after the last mode
    last_press = now
```

A mechanical button doesn't close cleanly — for a few milliseconds, its
metal contacts can bounce open and shut several times, which would look like
several rapid presses instead of one. **Debouncing** fixes this by ignoring
any press that comes in less than `DEBOUNCE_MS` (250 milliseconds) after the
last accepted one. The real button press still changes the mode instantly;
only its bouncy echoes get ignored.

### Two kinds of timing, side by side

```python title="20-main-template.py (lines 296-329)"
--8<-- "src/kits/halloween-60-button/20-main-template.py:296:329"
```

The main loop tracks two different things with `ticks_ms`/`ticks_diff` timers,
the same pattern from [Lab 11](11-monster-eyes.md#keeping-time-without-sleep):

- Has the **mode** changed? (`mode != current_mode`, set by the button's
  interrupt)
- In auto mode, has it been 10 seconds since the **pattern** last changed?
  (`ticks_diff(ticks_ms(), auto_start) >= AUTO_MS`)

Either change resets `step` back to `0` and clears the strip, so every
pattern always starts fresh instead of picking up mid-animation from whatever
the previous pattern left behind.

## Try it yourself

1. Change `AUTO_MS` to `5000` for a faster-cycling auto mode.
2. Reorder `patterns` so your favorite pattern plays first in auto mode.
3. Add your own twelfth pattern, following the tip above, and add it to the
   end of the `patterns` list.
4. Save this file onto the Pico as `main.py` (keep `20-main-template.py` too,
   as a backup). The Pico automatically runs `main.py` every time it powers
   up — now your costume starts its light show the moment the battery pack
   is plugged in, with no computer needed.

## Check your understanding

1. What three things does each item in the `patterns` list hold?
2. What does `button.irq(...)` do that's different from checking
   `button.value()` in a loop?
3. Why does the program ignore button presses that come in less than
   `DEBOUNCE_MS` after the last one?
4. What are the two different things the main loop keeps time for?
5. What would you need to do to make the Pico run this program by itself
   every time it's plugged in?

!!! success "Chapter complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    You built a real state machine with eleven light shows, an auto mode, and
    one responsive button — and it all started with a single blinking LED.
    You're already glowing, and now your whole costume glows with you!

**What's next:** Turn this kit's wiring into something wearable, save this
file as `main.py`, and take your light show out into the dark. Happy
Halloween!
