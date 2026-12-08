# Lab 5: Button Test

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    One button is all your costume needs to switch between eleven spooky
    shows! Before we hook it up to any lights, let's make sure the Pico can
    feel every press. Let's light this up!

**Program file:** [`05-button-test.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/05-button-test.py)

## What you'll learn

- How a button connected to **GND** reads as `0` when pressed
- What an **internal pull-up resistor** does
- How to read a pin's value with `.value()`
- How an `if` statement picks between two things to do

## What you'll need

- Your Pico wired to the push button, as shown in the
  [kit's wiring diagram](index.md#how-the-parts-connect)
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

You don't need the LED strip wired up for this lab.

## The program

This program prints the button's value in the Shell, ten times a second, and
also lights the Pico's built-in LED while the button is held down.

```python title="05-button-test.py"
--8<-- "src/kits/halloween-60-button/05-button-test.py"
```

Run it. The Shell fills with a stream of `1`s. Press and hold the button, and
the stream switches to `0`s — and the little LED near the Pico's USB
connector turns on while you hold it.

## How it works

### Pressed means zero

```python
# the button connects GPIO 15 to GND
# PULL_UP holds the pin at 3.3 volts (a 1) until the button pulls it to GND (a 0)
button = Pin(BUTTON_PIN, Pin.IN, Pin.PULL_UP)
```

`Pin.PULL_UP` turns on a resistor *inside* the Pico chip that gently holds
`BUTTON_PIN` at 3.3 volts — which code reads as `1` — whenever nothing else is
pulling on it. Your button's other leg is wired straight to **GND** (ground,
0 volts). Pressing the button connects the pin directly to `GND`, overpowering
the weak pull-up and dropping the reading to `0`.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    It feels backward at first: pressed is `0`, and *not* pressed is `1`. But
    this is exactly why the kit needs no extra resistor on your button — the
    Pico already has one built in. One less part to wire, one less thing to
    get wrong.

### Reading and reacting

```python
value = button.value()
print(value)
if value == 0:       # 0 means the button is pressed
    led.on()
else:
    led.off()
```

`.value()` reads the pin right now and returns `0` or `1`. The `if` statement
checks that value and chooses one of two paths: light the LED when the button
is pressed, or turn it off otherwise. The `else` is what runs whenever the
`if` condition is **not** true.

### Checking ten times a second

```python
sleep(0.1)           # wait 1/10th of a second
```

The loop checks the button, prints its value, and waits a tenth of a second,
over and over. That's fast enough that a press feels instant, but slow enough
not to flood the Shell with thousands of lines a second.

## Try it yourself

1. Change `sleep(0.1)` to `sleep(0.5)`. Press the button quickly — does the
   Shell still catch every press?
2. Add a message. Change `print(value)` to print `"pressed"` or `"released"`
   instead of `0` or `1`, using an `if` statement of your own.
3. Count presses. Add a variable that starts at `0` and adds `1` every time
   the button goes from released to pressed. (Hint: you'll need to remember
   what the *previous* reading was.)

## Check your understanding

1. Why does pressing the button make the pin read `0` instead of `1`?
2. What does `Pin.PULL_UP` do?
3. What is the difference between `if` and `else` in this program?
4. Why does the loop wait between readings instead of checking as fast as
   possible?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    Your button works, and your Pico can feel every press. That's the last
    piece you need before the real light shows begin.

**What's next:** In [Lab 6: Orange and Purple Chase](06-orange-and-purple-chase.md),
you'll combine moving pixels with a fading tail for your first real Halloween
pattern.
