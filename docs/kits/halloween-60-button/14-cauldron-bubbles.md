# Lab 14: Cauldron Bubbles

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    A witch's potion, bubbling away — green and purple bubbles rise from the
    bottom, grow brighter, and pop in a flash of white! Let's light this up!

**Program file:** [`14-cauldron-bubbles.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/14-cauldron-bubbles.py)

## What you'll learn

- How a list can **grow** with `.append(...)` and **shrink** with
  `.remove(...)`
- Why looping over `bubbles[:]` instead of `bubbles` matters when you're
  about to change the list
- How a percent chance, checked every step, decides when something new is
  born
- How a bubble's own "pop height" gives every bubble a different lifespan

## What you'll need

- Your Pico wired to the 60-pixel strip
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## The program

Green and purple bubbles are born at the bottom of the strip, rise and
brighten, and pop in a flash of white light when they reach their own random
height.

```python title="14-cauldron-bubbles.py"
--8<-- "src/kits/halloween-60-button/14-cauldron-bubbles.py"
```

Run it. The strip should glow dark green, with a few bubbles at a time rising
from pixel 0, brightening as they climb, and popping in white before they
reach the top.

## How it works

### A list that starts empty and grows

```python
bubbles = []             # each bubble is a list: [position, color, pop height]
```

Unlike [Lab 11](11-monster-eyes.md), which built its whole list of eyes once
before the show began, this program starts with an **empty** list. New
bubbles are born while the pattern runs, which means the list needs to be
able to grow — and later shrink — while the main loop keeps running.

### Giving birth to a bubble, with a percent chance

```python
if len(bubbles) < MAX_BUBBLES and randint(1, 100) <= NEW_BUBBLE_CHANCE:
    color = bubble_colors[randint(0, 1)]
    pop_height = randint(NUMBER_PIXELS // 3, NUMBER_PIXELS - 1)
    bubbles.append([0, color, pop_height])
```

`randint(1, 100) <= NEW_BUBBLE_CHANCE` rolls a random number from 1 to 100 and
checks whether it landed at or under `NEW_BUBBLE_CHANCE` (15). That gives
roughly a 15% chance, *every single step*, that a new bubble is born — as
long as there aren't already `MAX_BUBBLES` bubbles on the strip. `.append(...)`
adds the new bubble's `[position, color, pop_height]` list onto the end of
`bubbles`.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    Checking a small percent chance every step, instead of picking one exact
    moment for the next bubble, is a simple way to make something feel
    random and alive. [Lab 15](15-jack-o-lantern-fire.md)'s fire uses this
    same trick to decide when new sparks ignite.

### Looping over a copy, so removal is safe

```python
for bubble in bubbles[:]:
    position, color, pop_height = bubble
    if position >= pop_height:
        strip[position] = fade(pop_color, 1)   # pop!
        bubbles.remove(bubble)
    else:
        strip[position] = fade(color, 0.3 + 0.7 * position / pop_height)
        bubble[0] = position + 1
```

`bubbles[:]` makes a **copy** of the list to loop over, instead of looping
over `bubbles` itself. Removing an item from a list *while* you're looping
over that same list can skip items or cause errors — Python gets confused
about which item comes next. Looping over a safe copy, while still calling
`.remove(...)` on the real `bubbles` list, avoids that problem entirely.

### Brighter as it rises

```python
strip[position] = fade(color, 0.3 + 0.7 * position / pop_height)
```

`position / pop_height` is a fraction that grows from near `0` (just born) to
`1` (about to pop). Multiplying that fraction by `0.7` and adding `0.3` keeps
every bubble at least a little visible, even newborn ones, while still making
each bubble noticeably brighter the closer it gets to its own pop height.

## Try it yourself

1. Change `NEW_BUBBLE_CHANCE` to `30`. Does the cauldron look busier?
2. Change `MAX_BUBBLES` to `3`. Does the pattern feel calmer?
3. Make popped bubbles leave behind a lingering sparkle instead of
   disappearing instantly. (Hint: you'll need a second list for sparkles,
   similar to `bubbles`.)

## Check your understanding

1. Why does `bubbles` start as an empty list instead of being filled in
   ahead of time?
2. What does `randint(1, 100) <= NEW_BUBBLE_CHANCE` roughly control?
3. Why does the program loop over `bubbles[:]` instead of `bubbles`?
4. Why does each bubble get its own random `pop_height` instead of sharing
   one?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    You just managed a list that grows and shrinks while your program runs —
    the same pattern behind monsters spawning in a game, or messages
    appearing in a chat.

**What's next:** In [Lab 15: Jack-o'-Lantern Fire](15-jack-o-lantern-fire.md),
you'll build the classic fire algorithm that makes flames flicker and climb.
