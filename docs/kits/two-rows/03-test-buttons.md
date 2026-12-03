# Lab 3: Test the Buttons

This program prints a message every time a button is pressed or let go,
and lights up that button's row while you hold it down: Button 1 lights
Row 1 red, and Button 2 lights Row 2 blue.

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    A button is one of the simplest inputs there is — it is either pressed
    or it isn't. Let's teach the Pico to notice the difference!

**Program file:** [`03-test-buttons.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/two-rows/03-test-buttons.py)

## What You'll Learn

- Read a button as a 1 (not pressed) or a 0 (pressed)
- Print a message only when something **changes**
- Light up a strip the whole time a button is held down

## What You'll Need

- Your kit wired as shown on the [kit page](index.md#how-the-parts-connect)
- `config.py` saved on the Pico
- Thonny open on your computer

## The Program

This program checks both buttons many times a second and keeps each row
lit while its button is held.

```python
--8<-- "src/kits/two-rows/03-test-buttons.py"
```

Press and hold Button 1 — Row 1 turns red. Let go, and it turns off. Do
the same with Button 2 and Row 2 turns blue.

## How It Works

`now1 != last1` compares the button's reading right now to what it was
the last time through the loop. That is how the program knows the button
just **changed**, instead of printing the same message over and over
while you hold it down.

`strip1.fill(red if now1 == 0 else off)` is a shortcut for an `if`
statement. It picks `red` when the button reads 0 (pressed) and `off`
otherwise, then fills the whole row with that color.

Because the buttons use the Pico's pull-up resistor, a pin reads 1 when
nothing is touching it and 0 the moment you press the button.

## Try It Yourself

1. Swap `red` and `blue` in the code so Button 1 lights blue and Button 2
   lights red.
2. Add a third color, like `green`, and light the row that color while
   **both** buttons are pressed at once.

## Check Your Understanding

1. What number does a pin read when its button is not pressed?
2. Why does the program compare `now1` to `last1` instead of just printing
   every time through the loop?
3. What would happen to Row 1 if you deleted the line
   `strip1.fill(red if now1 == 0 else off)`?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrating">
    You did it! Your kit can now feel every press and every release.

## What's Next

Go on to [Lab 4: Blink the Strips](04-blink-strips.md).
