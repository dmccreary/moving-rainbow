# Lab 7: Button Test

This kit has **three** momentary push buttons: Knob 1's built-in button,
Knob 2's built-in button, and one standalone button. This program tests
all three at once, printing a name and a running count every time you
press one.

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    Three buttons, one program. Let's make sure every one of them is
    talking to the Pico. Let's light this up!

**Program file:** [`07-button-test.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/two-knobs-and-button/07-button-test.py)

## What You'll Learn

- Use an **interrupt** (code that runs the instant a button is pressed,
  instead of waiting to be asked)
- Give each button its own debounce timer, so pressing one never confuses
  the count of another
- Use the onboard LED as simple visual feedback

## What You'll Need

- Your kit wired as shown on the [kit page](index.md#how-the-parts-connect)
- `config.py` saved on the Pico
- Thonny open on your computer

## The Program

Each button gets its own `irq()` so a press is never missed, even while
the program is doing something else.

```python
--8<-- "src/kits/two-knobs-and-button/07-button-test.py"
```

Press Knob 1's button, Knob 2's button, or the standalone button. Each
one prints its own name, its GPIO pin number, and a count that goes up by
one, and the onboard LED toggles each time.

```text
Button pressed (GPIO 15 ) - count: 1
Knob 1 button pressed (GPIO 4 ) - count: 1
Knob 2 button pressed (GPIO 8 ) - count: 1
```

## How It Works

`knob1_button.irq(trigger=Pin.IRQ_FALLING, handler=button_callback)` tells
the Pico to run `button_callback` the instant that pin falls to 0 — no
matter what else the program is doing at that moment. This is called an
**interrupt**, and it's why a quick tap is never missed, even in a
program with a slow main loop.

Each button gets its **own** `_last_time` variable for debouncing,
instead of sharing one. If all three buttons shared a single debounce
timer, pressing one button could briefly block a real press on a
different button from counting.

## Try It Yourself

1. Change `DEBOUNCE_MS` to `50` and see if quick presses start double
   counting.
2. Add a fourth print that shows the **total** of all three counts added
   together.

## Check Your Understanding

1. What does `Pin.IRQ_FALLING` mean?
2. Why does each button need its own debounce timer instead of sharing
   one?
3. What happens on the onboard LED every time any button is pressed?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrating">
    You did it! All three buttons just proved they're ready to go.

## What's Next

Go on to [Lab 20: Main Template (All Modes)](20-main-template.md).
