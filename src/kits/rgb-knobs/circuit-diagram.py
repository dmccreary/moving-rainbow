#!/usr/bin/env python3
"""Wiring diagram for the RGB Knobs Kit (Moving Rainbow house style).

Pins come from config.py:
    NEOPIXEL_PIN = 0, BUTTON_PIN_1 = 15,
    RED_POT_PIN = 26, GREEN_POT_PIN = 27, BLUE_POT_PIN = 28

Run it from this folder (needs schemdraw):

    python3 circuit-diagram.py

It writes circuit-diagram.png and .svg into docs/kits/rgb-knobs/img/.
This file runs on your computer, not on the Pico.
"""

import os
import schemdraw
import schemdraw.elements as elm

DATA = "#cc7a00"   # amber - data and signal wires
PWR5 = "#c81e1e"   # red   - 5 V power
PWR3 = "#d6338a"   # pink  - 3.3 V power for the knobs
GND = "#222222"    # black - ground
LBL = "#111111"
EDGE = "#1b2536"

OUT_DIR = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "..",
    "docs", "kits", "rgb-knobs", "img"))

# x positions
PICO_L, PICO_R = 0.0, 3.2
BUS_3V3 = 7.4      # vertical 3.3 V wire that feeds the knobs
BUS_GND = 8.6      # vertical ground wire
FIVE_V_X = 9.6     # where the 5 V wire comes down to the pixels
PART_L, PART_R = 10.6, 14.6

# y positions
TOP_Y = 13.2       # 5 V rail
BOTTOM_Y = -3.2    # ground rail
PIXEL_5V, DIN_Y, PIXEL_GND = 11.4, 10.4, 9.4
V3_Y = 8.6
KNOBS = (("Blue knob (top)", 28, 6.8, "#d6e4ff"),
         ("Green knob (middle)", 27, 3.8, "#d8f3d8"),
         ("Red knob (bottom)", 26, 0.8, "#ffdede"))
BUTTON_Y = -1.6


def wire(d, color, *points, width=2):
    for start, end in zip(points, points[1:]):
        d += elm.Line().at(start).to(end).color(color).linewidth(width)


def dot(d, x, y, color):
    d += elm.Dot().at((x, y)).color(color)


def text(d, x, y, words, size=11, color=LBL, align="center"):
    d += elm.Label().at((x, y)).label(words, fontsize=size, color=color,
                                      halign=align, valign="center")


def block(d, x1, y1, x2, y2, fill):
    d += elm.Rect(corner1=(x1, y1), corner2=(x2, y2), fill=fill, color=EDGE).at((0, 0))


def build():
    d = schemdraw.Drawing()
    d.config(fontsize=11, lw=2)

    # Pico
    block(d, PICO_L, -2.4, PICO_R, 11.4, "#cfe0f5")
    text(d, 1.3, 4.5, "Raspberry\nPi Pico", 13)
    for name, y in (("GP0", DIN_Y), ("3V3", V3_Y), ("GP28", 6.8),
                    ("GP27", 3.8), ("GP26", 0.8), ("GP15", BUTTON_Y)):
        text(d, PICO_R - 0.15, y, name, align="right")
    text(d, PICO_L + 0.15, DIN_Y, "VBUS", align="left")
    text(d, PICO_L + 0.15, 0.0, "GND", align="left")

    # NeoPixels
    block(d, PART_L, 8.8, PART_R, 12.0, "#cdece6")
    for name, y in (("5V", PIXEL_5V), ("DIN", DIN_Y), ("GND", PIXEL_GND)):
        text(d, PART_L + 0.15, y, name, align="left")
    text(d, 13.1, DIN_Y, "12\nNeoPixels", 12)
    wire(d, DATA, (PICO_R, DIN_Y), (PART_L, DIN_Y))

    # knobs
    for name, pin, y, fill in KNOBS:
        block(d, PART_L, y - 1.2, PART_R, y + 1.2, fill)
        for label, dy in (("3V3", 0.8), ("middle", 0.0), ("GND", -0.8)):
            text(d, PART_L + 0.15, y + dy, label, 10, align="left")
        text(d, 13.1, y, name.replace(" (", "\n("), 11)
        wire(d, DATA, (PICO_R, y), (PART_L, y))
        wire(d, PWR3, (BUS_3V3, y + 0.8), (PART_L, y + 0.8))
        wire(d, GND, (BUS_GND, y - 0.8), (PART_L, y - 0.8))

    # 3.3 V bus
    wire(d, PWR3, (PICO_R, V3_Y), (BUS_3V3, V3_Y), (BUS_3V3, KNOBS[-1][2] + 0.8))
    for _, _, y, _ in KNOBS[:-1]:
        dot(d, BUS_3V3, y + 0.8, PWR3)

    # mode button
    wire(d, DATA, (PICO_R, BUTTON_Y), (4.6, BUTTON_Y))
    d += elm.Button().at((4.6, BUTTON_Y)).to((6.4, BUTTON_Y)).color(DATA)
    text(d, 5.5, BUTTON_Y - 0.6, "Mode button", 10)
    wire(d, GND, (6.4, BUTTON_Y), (BUS_GND, BUTTON_Y))

    # ground bus and rail
    wire(d, GND, (PART_L, PIXEL_GND), (BUS_GND, PIXEL_GND), (BUS_GND, BOTTOM_Y))
    for _, _, y, _ in KNOBS:
        dot(d, BUS_GND, y - 0.8, GND)
    dot(d, BUS_GND, BUTTON_Y, GND)
    wire(d, GND, (PICO_L, 0.0), (-1.2, 0.0), (-1.2, BOTTOM_Y))
    wire(d, GND, (-2.4, BOTTOM_Y), (PART_R, BOTTOM_Y), width=3)
    dot(d, -1.2, BOTTOM_Y, GND)
    dot(d, BUS_GND, BOTTOM_Y, GND)
    d += elm.Ground().at((1.5, BOTTOM_Y)).color(GND)

    # 5 V from USB to the pixels
    wire(d, PWR5, (PICO_L, DIN_Y), (-1.2, DIN_Y), (-1.2, TOP_Y),
         (FIVE_V_X, TOP_Y), (FIVE_V_X, PIXEL_5V), (PART_L, PIXEL_5V))
    text(d, 4.5, TOP_Y + 0.35, "VBUS (+5 V from the USB cable)", 11, PWR5)

    # legend and title
    y = 16.0
    text(d, -2.4, y + 0.6, "Wire colors", align="left")
    for color, words in ((PWR5, "Power (+5 V)"), (PWR3, "Power (+3.3 V)"),
                         (DATA, "Data / signal"), (GND, "Ground (GND)")):
        wire(d, color, (-2.4, y), (-1.4, y))
        text(d, -1.2, y, words, 10, align="left")
        y -= 0.55
    text(d, 8.5, 15.8, "RGB Knobs Kit - Wiring Diagram", 15)
    return d


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    d = build()
    for ext in ("svg", "png"):
        path = os.path.join(OUT_DIR, "circuit-diagram." + ext)
        d.save(path, transparent=False)
        print("wrote", path)


if __name__ == "__main__":
    main()
