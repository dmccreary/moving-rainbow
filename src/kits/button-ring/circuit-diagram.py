#!/usr/bin/env python3
"""Wiring diagram for the Button Ring Kit (Moving Rainbow house style).

Pins come from config.py:
    NEOPIXEL_PIN = 0, RED_BUTTON_PIN = 12, GREEN_BUTTON_PIN = 13,
    BLUE_BUTTON_PIN = 14, MODE_BUTTON_PIN = 15

Run it from this folder (needs schemdraw):

    python3 circuit-diagram.py

It writes circuit-diagram.png and .svg into docs/kits/button-ring/img/.
This file runs on your computer, not on the Pico.
"""

import math
import os
import schemdraw
import schemdraw.elements as elm

DATA = "#cc7a00"   # amber - data and signal wires
PWR = "#c81e1e"    # red   - battery / USB power
GND = "#222222"    # black - ground
LBL = "#111111"
EDGE = "#1b2536"

OUT_DIR = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "..",
    "docs", "kits", "button-ring", "img"))

# x positions
BATTERY_X = -5.6
PICO_L, PICO_R = 0.0, 3.2
PICO_BUS = -1.4    # where the Pico's power and ground wires run up and down
BUS_GND = 8.4      # ground wire shared by the ring and the buttons
FIVE_V_X = 9.4     # where the power wire comes down to the ring
RING_L, RING_R = 10.4, 16.4

# y positions
TOP_Y = 12.4       # power rail
BOTTOM_Y = -2.6    # ground rail
PIXEL_5V, DIN_Y, PIXEL_GND = 9.8, 8.8, 7.8
BUTTONS = (("Red button", 12, 6.0, "#d42020"),
           ("Green button", 13, 4.2, "#1c8a34"),
           ("Blue button", 14, 2.4, "#1d4fd0"),
           ("Mode button (small, red)", 15, 0.6, "#d42020"))


def wire(d, color, *points, width=2):
    for start, end in zip(points, points[1:]):
        d += elm.Line().at(start).to(end).color(color).linewidth(width)


def dot(d, x, y, color, radius=0.075):
    d += elm.Dot(radius=radius).at((x, y)).color(color)


def text(d, x, y, words, size=11, color=LBL, align="center"):
    d += elm.Label().at((x, y)).label(words, fontsize=size, color=color,
                                      halign=align, valign="center")


def block(d, x1, y1, x2, y2, fill):
    # theta(0) stops the block from turning with the part drawn before it
    d += elm.Rect(corner1=(x1, y1), corner2=(x2, y2), fill=fill, color=EDGE).at((0, 0)).theta(0)


def build():
    d = schemdraw.Drawing()
    d.config(fontsize=11, lw=2)

    # Pico
    block(d, PICO_L, -0.6, PICO_R, 10.4, "#cfe0f5")
    text(d, 1.35, 5.1, "Raspberry\nPi Pico", 13)
    text(d, PICO_R - 0.15, DIN_Y, "GP0", align="right")
    for _, pin, y, _ in BUTTONS:
        text(d, PICO_R - 0.15, y, "GP%d" % pin, align="right")
    text(d, PICO_L + 0.15, DIN_Y, "VSYS", align="left")
    text(d, PICO_L + 0.15, 0.6, "GND", align="left")

    # ring: a block with 24 small lights drawn in a circle
    block(d, RING_L, 5.8, RING_R, 11.2, "#cdece6")
    for name, y in (("5V", PIXEL_5V), ("DIN", DIN_Y), ("GND", PIXEL_GND)):
        text(d, RING_L + 0.15, y, name, align="left")
    cx, cy, radius = 14.0, 8.5, 2.0
    for i in range(24):
        angle = math.radians(90 - i * 15)
        dot(d, cx + radius * math.cos(angle), cy + radius * math.sin(angle), "#5a6b7d", 0.13)
    text(d, cx, cy, "24-pixel\nNeoPixel\nring", 12)
    wire(d, DATA, (PICO_R, DIN_Y), (RING_L, DIN_Y))

    # buttons
    for name, _, y, color in BUTTONS:
        wire(d, DATA, (PICO_R, y), (4.7, y))
        d += elm.Button().at((4.7, y)).to((6.6, y)).color(DATA)
        text(d, 5.65, y - 0.55, name, 10, color)
        wire(d, GND, (6.6, y), (BUS_GND, y))
        dot(d, BUS_GND, y, GND)

    # ground bus and rail
    wire(d, GND, (RING_L, PIXEL_GND), (BUS_GND, PIXEL_GND), (BUS_GND, BOTTOM_Y))
    dot(d, BUS_GND, BOTTOM_Y, GND)
    wire(d, GND, (PICO_L, 0.6), (PICO_BUS, 0.6), (PICO_BUS, BOTTOM_Y))
    dot(d, PICO_BUS, BOTTOM_Y, GND)
    wire(d, GND, (BATTERY_X, BOTTOM_Y), (RING_R, BOTTOM_Y), width=3)
    d += elm.Ground().at((1.6, BOTTOM_Y)).color(GND)
    text(d, 11.0, BOTTOM_Y + 0.35, "Ground (GND)", 11, GND, align="left")

    # power rail to the Pico and the ring
    wire(d, PWR, (BATTERY_X, TOP_Y), (RING_R, TOP_Y), width=3)
    wire(d, PWR, (PICO_L, DIN_Y), (PICO_BUS, DIN_Y), (PICO_BUS, TOP_Y))
    dot(d, PICO_BUS, TOP_Y, PWR)
    wire(d, PWR, (FIVE_V_X, TOP_Y), (FIVE_V_X, PIXEL_5V), (RING_L, PIXEL_5V))
    dot(d, FIVE_V_X, TOP_Y, PWR)
    text(d, 4.0, TOP_Y + 0.35, "Power (VSYS): about 4.5 V from the batteries", 11, PWR)

    # batteries and power switch
    wire(d, PWR, (BATTERY_X, TOP_Y), (BATTERY_X, 10.4))
    d += elm.Switch().at((BATTERY_X, 8.4)).to((BATTERY_X, 10.4)).color(PWR)
    text(d, BATTERY_X + 0.5, 9.2, "Power\nswitch", align="left")
    wire(d, PWR, (BATTERY_X, 8.4), (BATTERY_X, 6.4))
    block(d, BATTERY_X - 1.4, 2.8, BATTERY_X + 1.4, 6.4, "#ffe9b8")
    text(d, BATTERY_X, 6.0, "+", 14, PWR)
    text(d, BATTERY_X, 4.6, "3 AA batteries\n4.5 V", 11)
    text(d, BATTERY_X, 3.2, "-", 16, GND)
    wire(d, GND, (BATTERY_X, 2.8), (BATTERY_X, BOTTOM_Y))

    # legend and title
    y = 15.2
    text(d, BATTERY_X - 1.4, y + 0.6, "Wire colors", align="left")
    for color, words in ((PWR, "Power"), (DATA, "Data / signal"), (GND, "Ground (GND)")):
        wire(d, color, (BATTERY_X - 1.4, y), (BATTERY_X - 0.4, y))
        text(d, BATTERY_X - 0.2, y, words, 10, align="left")
        y -= 0.55
    text(d, 5.6, 15.4, "Button Ring Kit - Wiring Diagram", 16)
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
