---
title: "Simon Kit: Wiring and Schematic"
description: "The hookup diagram, pin tables and full schematic for the Simon kit: a Raspberry Pi Pico, a 24-pixel ring, a MAX98357A amplifier, four buttons and battery power."
---

# Wiring and Schematic

Unplug the USB cable and switch off the batteries before you move any wire.

## Hookup Diagram

[![Hookup diagram. The NeoPixel ring's data wire goes to GP0 through a 330 ohm resistor. The amplifier uses GP8 to GP11. The red and green buttons use GP12 and GP13, and the blue and yellow buttons use GP14 and GP15. The batteries go through a switch and a diode to the plus rail, which feeds VSYS, the ring and the amplifier.](img/hookup.svg)](img/hookup.svg)

*Click the diagram to see it larger.*

The two long rails of the breadboard carry power. The **+ rail** is the battery power after the
switch and diode, and the **- rail** is ground.

## Power

| From | To |
|------|----|
| Battery box red wire (+) | One side of the switch |
| Other side of the switch | Plain end of the diode |
| **Striped** end of the diode | + rail |
| Battery box black wire (-) | - rail |
| + rail | Pico VSYS (pin 39) |
| - rail | Pico GND (pin 38) |
| 470 uF capacitor long leg | + rail |
| 470 uF capacitor striped side (short leg) | - rail |

!!! mascot-warning "Use VSYS, Not VBUS"
    ![Pixel holding up both hands](../../img/mascot/warning.png){ class="mascot-admonition-img" }
    VBUS has power only while a USB cable is plugged in. If the ring or the amplifier is on VBUS, your box works at your desk and goes dark and silent on batteries.

## NeoPixel Ring

| Ring pad | Goes to |
|----------|---------|
| 5V (or VCC) | + rail |
| GND | - rail |
| DI (data **in**) | 330 ohm resistor, then GP0 (pin 1) |

The pad marked **DO** is data *out*. Leave it empty.

## Amplifier and Speaker

| Amplifier pin | Goes to |
|---------------|---------|
| BCLK | GP8 (pin 11) |
| LRC | GP9 (pin 12) |
| DIN | GP10 (pin 14) |
| GAIN | GP11 (pin 15) |
| SD | no wire |
| GND | - rail |
| Vin | + rail |
| Screw terminal | The speaker's two wires, either way around |

!!! mascot-warning "Cross the First Two Wires"
    ![Pixel holding up both hands](../../img/mascot/warning.png){ class="mascot-admonition-img" }
    The board prints its pins as LRC, BCLK, DIN, GAIN, but MicroPython needs LRC on the pin right **after** BCLK. Plug LRC into GP9 and BCLK into GP8, or the speaker stays silent. Physical pin 13, between GP9 and GP10, is ground, so skip it.

## Buttons

Each button connects its pin to the - rail. No resistors are needed, because the program turns on the
Pico's built-in pull-up resistors.

| Button | Corner of the box | Pico pin |
|--------|-------------------|----------|
| Red | Top left | GP12 (pin 16) |
| Green | Top right | GP13 (pin 17) |
| Blue | Bottom right | GP14 (pin 19) |
| Yellow | Bottom left | GP15 (pin 20) |

If a button has four legs, use two that are **diagonally** across from each other.

## Full Schematic

[![Schematic. A three-AA battery feeds a power switch, a Schottky diode and a 470 microfarad capacitor to the VSYS net. The Pico drives a chain of 24 WS2812B pixels through a 330 ohm resistor, a MAX98357A amplifier module with a speaker, and four push buttons to ground.](img/schematic.svg)](img/schematic.svg)

*Click the schematic to see it larger.*

The Python program that draws both pictures is
[`circuit-diagram.py`](https://github.com/dmccreary/moving-rainbow/blob/master/src/kits/simon/circuit-diagram.py).

## Check Before You Power On

1. The diode's stripe points toward the + rail.
2. BCLK is on GP8 and LRC is on GP9.
3. The ring's data wire goes to DI, not DO.
4. Nothing is connected to the amplifier's SD pin.
5. The capacitor's striped side is on the - rail.
6. No bare wire joins the + rail and the - rail.

Next, [load the software and test each part](testing.md).
