# Lab 6: Walk the Pixels

!!! tip "Pixel says..."
    <img src="../../../img/mascot/welcome.png" class="mascot-admonition-img" alt="Pixel waves hello">
    I'm going for a walk, and I'm visiting every pixel on the matrix! Watch my path. It will tell us how
    the pixels are numbered. Let's light this up!

**Program file:** [`06-walk-pixels.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/16x16-matrix-accel/06-walk-pixels.py)

## What you'll learn

- How the 256 pixels are numbered from 0 to 255
- How `strip[i]` with a loop variable picks each pixel in turn
- How to erase a pixel in memory
- What a **zig-zag** (serpentine) panel is, and how to tell if yours is one
- How two settings in `config.py` describe the path

## What you'll need

- Your kit, with the matrix wired as shown in the [Kit Guide](index.md)
- `config.py` saved on the Pico
- Thonny open and connected to your Pico
- A quick look at [Lab 05: Move a Pixel](../../labs/05-move.md) in the base labs. It uses the same idea

## The program

This program lights one pixel at a time, in purple, starting at pixel 0 and ending at pixel 255.

```python title="06-walk-pixels.py"
--8<-- "src/kits/16x16-matrix-accel/06-walk-pixels.py"
```

Hold the kit in your hands and run it. A purple pixel starts in the lower-right corner and climbs the right edge to the upper-right corner. Then it steps one column to the left and runs back down. It keeps going up and down until it reaches the left edge. It takes about eight seconds to visit all 256 pixels.

```text
Test 06: Walk the Pixels (version 1.0.0)
```

Here are the pixel numbers on this kit's matrix. Pixel 0 is in the lower-right corner. Each **line** (one straight run of the path) has 16 pixels. On this kit, the lines are columns.

![A simulated 16x16 grid of LEDs, each labeled with its pixel number. The right column counts up from 0 at the bottom to 15 at the top. The next column to the left counts down from 16 at the top to 31 at the bottom. The left column runs from 240 at the top to 255 at the bottom.](./img/pixel-numbers.png){ width="480" }

*This picture was drawn by a computer simulator.*

## How it works

### Let the loop pick the pixel

```python
for i in range(NUMBER_PIXELS):
    strip[i] = (40, 0, 40)
```

The variable `i` is the counter from the `for` loop. Each time around, `i` gets one bigger: 0, 1, 2, and so on up to 255. So `strip[i]` lights a different pixel each time. The color `(40, 0, 40)` is red plus blue, which makes purple.

### Write, wait, erase

```python
strip.write()
sleep(0.03)
strip[i] = (0, 0, 0)    # erased by the next write()
```

First `strip.write()` shows the pixel. Then `sleep(0.03)` holds it for three hundredths of a second. The last line turns pixel `i` off *in memory*. The matrix does not change yet. The next trip lights pixel `i + 1`. Its `strip.write()` sends the whole picture: old pixel off, new pixel on.

One write per step is a rule of this kit. The matrix needs a short quiet moment after each write. Two writes in a row can leave it too little time.

!!! info "Key idea"
    Line 0 holds pixels 0 to 15, line 1 holds 16 to 31, and so on. Line 0 is the right edge of the matrix. Every line after it is one column farther left. You will use this in the next lab.

### What is a zig-zag panel?

Look at pixels 15 and 16 in the picture. They are side by side at the top. Line 0 runs up, line 1 runs down, and the path keeps snaking back and forth. That is a **zig-zag** panel. Another name for it is **serpentine**, which means "like a snake."

On other panels, every line runs in the same direction. After pixel 15, the walk would jump back to the bottom to start line 1.

### Tell the programs about your panel

Two settings in `config.py` describe the path:

```python
SERPENTINE = True
FIRST_LINE = "LR-UR"
```

`SERPENTINE` is `True` when the path is a zig-zag. `FIRST_LINE` names two corners. The first is where pixel 0 is. The second is where the first line ends. So `"LR-UR"` means *lower right to upper right*.

Here are the letters:

| Letters | Corner |
|---------|--------|
| `UL` | Upper left |
| `UR` | Upper right |
| `LL` | Lower left |
| `LR` | Lower right |

Watch your walk. If your pixel takes a different path, change these two settings to match what you see. For example, a walk that starts in the upper left and runs along the top is `"UL-UR"`. Save `config.py` on the Pico.

This program always follows the wire, so its path stays the same when you change the settings. The settings matter in the next lab.

## Try it yourself

1. Change the speed. Set `sleep(0.03)` to `sleep(0.01)`. Time how long a trip takes. How long should it take?
2. Walk only the right edge. Change `range(NUMBER_PIXELS)` to `range(16)`. Then change it to `range(16, 32)`. Which column do you see now? Which way does the pixel move?
3. Hop along the bottom edge. Change `range(NUMBER_PIXELS)` to `range(0, 256, 32)`. The third number in `range` is the step size. Why does the pixel skip every other column? Now try a step of 16. What does the zig-zag do to the hops?
4. Walk backwards. Use `range(255, -1, -1)`. Where does the walk begin now?

## Check your understanding

1. What is the number of the pixel in the upper-left corner? What about the lower-right corner?
2. What does `i` stand for in `strip[i]`?
3. How many pixels are in each line? Which pixel starts line 2?
4. About how long does one trip take at `sleep(0.03)`? How did you work it out?
5. How would the walk look on a panel that is not a zig-zag?

!!! success "Lab complete!"
    <img src="../../../img/mascot/celebration.png" class="mascot-admonition-img" alt="Pixel celebrates">
    You mapped all 256 pixels! Knowing the numbers is the key to drawing anywhere you like.

**What's next:** In [Lab 7: X-Y Corners](07-xy-corners.md), you will write a function that finds pixel numbers.
