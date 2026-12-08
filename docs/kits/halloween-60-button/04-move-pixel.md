# Lab 4: Move a Pixel

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    One pixel is fun. A pixel that *moves* is where the magic starts! This
    lab uses a `for` loop to visit every spot on the strip, one after
    another. Let's light this up!

**Program file:** [`04-move-pixel.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/halloween-60-button/04-move-pixel.py)

## What you'll learn

- How a `for` loop visits every pixel, one at a time
- How `range(NUMBER_PIXELS)` counts from 0 up to the last pixel
- Why turning a pixel off *before* `strip.write()` makes it look like motion
- How a loop can start over automatically and run forever

## What you'll need

- Your Pico wired to the 60-pixel strip
- `config.py` saved on the Pico
- Thonny open and connected to your Pico

## The program

This program moves a single orange pixel down the whole strip, one pixel at
a time, then starts over at the beginning.

```python title="04-move-pixel.py"
--8<-- "src/kits/halloween-60-button/04-move-pixel.py"
```

Run it. You should see one orange pixel travel smoothly from one end of the
strip to the other, then jump back to the start and do it again.

## How it works

### Counting with range

```python
for i in range(NUMBER_PIXELS):
```

`range(NUMBER_PIXELS)` produces every whole number from `0` up to (but not
including) `NUMBER_PIXELS`. Since `NUMBER_PIXELS` is 60, `i` takes on the
values `0, 1, 2, ... 59` — one value for every pixel on the strip. The `for`
loop runs its indented lines once for each of those values.

!!! info "Pixel thinks..."
    <img src="../../../img/mascot/thinking.png" class="mascot-admonition-img" alt="Pixel thinking">
    `i` is a variable, but it's a *loop variable* — its value changes
    automatically every time the loop goes around again. You didn't have to
    write `strip[0]`, then `strip[1]`, then `strip[2]`... 60 separate times.
    One line of code using `i` does the job of 60.

### Light it, show it, then erase it

```python
strip[i] = orange       # turn on the pixel at position i
strip.write()           # show it
sleep(DELAY)
# erase it in memory only - the next write() shows the change
strip[i] = off
```

Each time through the loop, the program lights up pixel `i`, shows it, waits
a moment, and then sets pixel `i` back to `off` — but it does **not** call
`strip.write()` again right away. Setting a pixel's color only changes a
number in the Pico's memory. The strip itself doesn't change until the *next*
`strip.write()`, at the top of the next trip through the loop. That next
write both turns pixel `i` off and turns pixel `i + 1` on, in the very same
flash of light — which is what makes it look like the pixel is sliding
smoothly along the strip, instead of blinking on and off as it goes.

### Starting over, forever

```python
while True:
    for i in range(NUMBER_PIXELS):
        ...
```

The `for` loop finishes after pixel 59. But it's sitting inside a
`while True:` loop, so as soon as the `for` loop ends, the whole thing starts
again from pixel 0. One loop inside another loop is called a **nested loop**.

## Try it yourself

1. Change the speed. Try `DELAY = 0.01` for a fast sweep, or `DELAY = 0.2`
   for a slow crawl.
2. Change the color. Try purple: `(int(140 * BRIGHTNESS), 0, int(255 * BRIGHTNESS))`.
3. Make it move backward. Change `range(NUMBER_PIXELS)` to
   `range(NUMBER_PIXELS - 1, -1, -1)` — can you predict which direction the
   pixel will travel before you run it?

## Check your understanding

1. What values does `i` take on during `for i in range(NUMBER_PIXELS):`?
2. Why doesn't the strip change the instant `strip[i] = off` runs?
3. What would happen if the line `strip[i] = off` were deleted?
4. What is a nested loop? Point to the two loops in this program.

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    You just animated your first pixel! Every moving light show in this kit —
    comets, ghosts, bats — starts from this same loop-and-erase trick.

**What's next:** In [Lab 5: Button Test](05-button-test.md), you'll wire up
the one button your costume will use to change patterns.
