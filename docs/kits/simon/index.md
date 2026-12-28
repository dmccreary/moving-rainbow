---
title: "Simon Kit"
description: "Build a talking memory game: a Raspberry Pi Pico, a ring of 24 color lights, four corner buttons and a speaker. Watch the pattern, repeat it, and match seven to win."
---

# Simon Kit: Match the Colors and Sounds

!!! mascot-welcome "Can You Remember Seven?"
    ![Pixel waving welcome](../../img/mascot/welcome.png){ class="mascot-admonition-img" }
    This box plays a pattern of lights and notes. Then it waits for you to play it back! You'll build it, teach it to talk in your voice, and challenge your friends. Let's light this up!

The **Simon kit** is a memory game in a box. A ring of 24 lights is split into four quarters, and each
quarter faces a big button in the corner of the box. Every color has its own note. The pattern starts
with one step and grows by one each round. Match seven patterns and you win.

!!! note "Testing so far"
    The ring, button and speaker tests work on a built kit. The voice test and the full game have
    not been confirmed on a kit yet.

## How to Play

1. Turn on the power switch. A rainbow comet spins around the ring.
2. After a short pause the box says, "Match the pattern of colors and sounds."
3. The ring glows and "breathes" while it waits. Press **one** button to start.
4. Watch and listen to the pattern.
5. When all four quarters glow softly, it's your turn. Press the buttons in the same order.
6. A match earns "Great job!", "Good job!" or "Amazing!". Green pixels show how many you have.
7. Match 7 patterns to hear "Hooray! You WON!" and see a show of many colors.

You get one second chance. After the first mistake the box blinks the color you missed, says "Try
again!" and plays the same pattern. The second mistake ends the game, and white pixels show your
score. Waiting more than 8 seconds for a button counts as a mistake.

| Corner | Button | Note |
|--------|--------|------|
| Top left | Red | E (659 Hz) |
| Top right | Green | G (784 Hz) |
| Bottom right | Blue | C (523 Hz) |
| Bottom left | Yellow | high C (1047 Hz) |

The four notes make a C major chord, so every pattern sounds like a little tune.

## Secret Button Combos

Hold **two** buttons while you turn the box on, or any time the ring is breathing.

| Hold these | What happens |
|------------|--------------|
| Red + Yellow (left side) | Match **3** patterns (little kids) |
| Red + Green (top) | Match **5** patterns |
| Green + Blue (right side) | Match **10** patterns |
| Blue + Yellow (bottom) | Match **15** patterns (memory champions) |
| Red + Blue (corner to corner) | Change the loudness: quiet, medium, loud |
| Green + Yellow (corner to corner) | Free play, a four-note piano. Hold two buttons for a second to leave |

The box shows a new goal as that many white pixels. It goes back to 7 when you switch it off.

Two more things happen on their own. The pattern plays faster as it gets longer, and after 3 minutes
with no presses the lights go out. One press wakes them.

## The Parts

| Part | What it does |
|------|--------------|
| Raspberry Pi Pico (or Pico 2, W or not) | Runs the game |
| 24-pixel WS2812B NeoPixel ring | Shows the colors |
| MAX98357A I2S amplifier and a 3 W, 4 or 8 ohm speaker | Play the notes and voices |
| Four large momentary push buttons: red, green, blue, yellow | One in each corner |
| On/off switch | Turns the box on |
| 3 x AA battery box | Powers the box with about 4.5 V |
| 1N5817 Schottky diode | Keeps USB power out of the batteries |
| 470 uF capacitor (10 V or more) | Steadies the power when the speaker gets loud |
| 330 ohm resistor | Protects the first pixel's data pin |
| Breadboard, jumper wires and a box | Hold it all together |

The amplifier and speaker are the same ones the Open Study Buddy kits use. See that book's
[Purchasing Guide](https://dmccreary.github.io/open-study-buddy/learning-graph/teachers-guide/)
for where to find them.

## Build It

| Step | Page | What you do |
|------|------|-------------|
| 1 | [Wiring and Schematic](wiring.md) | Connect the parts and the power |
| 2 | [Load and Test](testing.md) | Upload the files, then test one part at a time |
| 3 | [Record Your Voice](record-voices.md) | Use QuickTime Player to make the box talk like you |
| 4 | [How the Game Works](how-it-works.md) | Read the ideas behind the program |

All the programs are in
[`src/kits/simon`](https://github.com/dmccreary/moving-rainbow/tree/master/src/kits/simon).

## Label for the Bottom of the Box

Print the [4 x 4 inch instruction label](label.html) at 100% scale, cut it out and stick it under the
box. Its QR code opens this page.

## Ideas for the Box

- Put the four buttons at the corners, in the order red, green, blue, yellow going clockwise.
- Center the ring so that each quarter points at its button.
- Cover the ring with thin white plastic or paper to blend each quarter into one glow.
- Drill a group of holes over the speaker, or you'll hardly hear it.
- Keep the battery box and the Pico's USB socket easy to reach.
- For small children, close the box with screws, because batteries and small parts are dangerous to swallow.

!!! mascot-celebration "Great Work, Game Maker!"
    ![Pixel celebrating](../../img/mascot/celebration.png){ class="mascot-admonition-img" }
    You've got a box that lights, plays and talks. Now see who can remember the longest pattern!
