# Lab 16: Lightning Storm

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Dark purple clouds roll by, and then — flash! A bolt of lightning strikes,
    flickers a few times, and fades into an eerie glow. This is the most
    advanced pattern in the kit, and it's built on a big idea: the **state
    machine**. Let's light this up!

**Program file:** [`16-lightning-storm.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/16-lightning-storm.py)

## What you'll learn

- What a **state machine** is, and why "calm, flash, dark, glow" are its
  states
- How a sine wave can draw something that looks like soft, rolling clouds
- How one variable (`state`) controls which block of code runs each step
- How to time several short events in a row without ever calling `sleep()`
  for longer than one step

## What you'll need

- Your Pico wired to the 60-pixel strip
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## The program

Rolling purple clouds drift across the strip. Every so often, lightning
strikes one stretch of the strip, flashes white two or three times, and fades
into a soft purple glow before the sky goes calm again.

```python title="16-lightning-storm.py"
--8<-- "src/kits/halloween-60-button/16-lightning-storm.py"
```

Run it. You should see soft rolling purple clouds most of the time, with an
occasional bright white flash somewhere along the strip that flickers and
fades into a glow.

## How it works

### Clouds from a sine wave

```python
cloud_time += 0.05
for i in range(NUMBER_PIXELS):
    wave = (sin(i * 0.3 + cloud_time) + 1) / 2      # 0.0 to 1.0
    strip[i] = fade(cloud, 0.1 + 0.4 * wave)
```

`sin(...)` (sine, from trigonometry) always returns a number between `-1` and
`1`, smoothly rising and falling. `(sin(...) + 1) / 2` shifts that into a
smooth `0.0` to `1.0` range instead — perfect for a fade amount. Using
`i * 0.3` means each pixel reads the wave at a slightly different point,
which is what makes the brightness ripple gently along the strip instead of
changing everywhere at once. Adding `cloud_time`, which grows every step,
slowly slides the whole wave pattern along, so the clouds appear to roll.

### What is a state machine?

A **state machine** is a program that is always in exactly one of a few named
**states**, and does different things depending on which one it's in. This
storm has four states:

| State | What's happening | What ends it |
|-------|-------------------|----------------|
| `"calm"` | Just the rolling clouds | A timer counts down to the next strike |
| `"flash"` | A stretch of the strip flashes white | A short timer (60 ms) |
| `"dark"` | A brief gap between flashes | A short timer (50-150 ms) |
| `"glow"` | The bolt's afterglow fades out | `glow_level` counts down to 0 |

```python
state = "calm"
```

The variable `state` always holds one of these four text strings. Every trip
through the main loop checks `state` and runs only the one block of code that
matches.

### One variable decides which code runs

```python
if state == "calm":
    ...
elif state == "flash":
    ...
elif state == "dark":
    ...
elif state == "glow":
    ...
```

This chain of `if`/`elif` is called **dispatch** — it picks exactly one path
out of several, based on a single value. Each block only needs to worry about
its *own* job: `"calm"` watches the clock for the next strike, `"flash"`
lights up the bolt, and so on. None of them need to know what the others do.

### Switching states, and timing without sleep

```python
elif state == "flash":
    for i in range(bolt_start, min(bolt_end, NUMBER_PIXELS)):
        strip[i] = fade(lightning, 1)
    if ticks_diff(now, state_end) >= 0:
        flashes_left -= 1
        if flashes_left > 0:
            state = "dark"
            state_end = now + randint(50, 150)
        else:
            state = "glow"
            glow_level = 1.0
```

`state_end` holds the clock time when the *current* state should end.
Comparing it with `ticks_diff(now, state_end)` — the same timing trick from
[Lab 11](11-monster-eyes.md#keeping-time-without-sleep) — tells the program
when it's time to move on. Changing `state` to a new string is the entire
"switch": the very next time through the loop, a different `elif` branch
takes over.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    Notice that `strip.write()` and `sleep(DELAY)` only happen **once**, at
    the very bottom of the main loop — outside all four states. No matter
    which state is active, the loop always finishes the same way. That keeps
    the whole animation running at one smooth, steady pace.

## Try it yourself

1. Change `flashes_left = randint(2, 3)` to `randint(1, 1)` for single
   flashes instead of flickering bolts.
2. Make strikes more frequent by changing `randint(2000, 6000)` (in the
   `"glow"` state) to `randint(500, 1500)`.
3. Add a fifth state, `"rumble"`, that dims the whole strip briefly right
   after a `"glow"` finishes, before returning to `"calm"`.

## Check your understanding

1. What are the four states in this storm, and what does each one do?
2. What does `state == "flash"` check, and why does only one `elif` branch
   ever run per step?
3. What does `state_end` keep track of?
4. Why do `strip.write()` and `sleep(DELAY)` live outside the `if`/`elif`
   chain instead of inside every branch?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    You just built a real state machine — the same idea behind traffic
    lights, game menus, and vending machines. Lightning has never taught so
    much computer science!

**What's next:** In [Lab 20: The Main Template](20-main-template.md), you'll
combine every pattern from Labs 6 through 16 into one program your costume
can run on its own, switched by a single button.
