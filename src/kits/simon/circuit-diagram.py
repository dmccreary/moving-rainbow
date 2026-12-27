#!/usr/bin/env python3
"""Hookup diagram and full schematic for the Simon Kit.

Pins come from config.py. This file runs on your computer, not on the Pico.
Run it from this folder (needs schemdraw and matplotlib):

    python3 circuit-diagram.py

It writes hookup.svg/.png and schematic.svg/.png into
open-study-buddy/docs/kits/simon/img/ (that repository must sit beside
moving-rainbow).
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch
import schemdraw
import schemdraw.elements as elm

OUT_DIR = os.path.normpath(os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..",
    "open-study-buddy", "docs", "kits", "simon", "img"))

PWR = "#c81e1e"
GND = "#222222"
EDGE = "#1b2536"

# ------------------------------------------------------------ hookup diagram

ax = None


def box(x, y, w, h, fill, title="", size=11):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.8",
                                fc=fill, ec=EDGE, lw=1.5, zorder=2))
    if title:
        text(x + w / 2, y + h / 2, title, size, weight="bold")


def text(x, y, words, size=9, color="#111111", ha="center", weight="normal"):
    ax.text(x, y, words, fontsize=size, color=color, ha=ha, va="center",
            fontweight=weight, zorder=6)


def wire(color, *points):
    xs, ys = zip(*points)
    ax.plot(xs, ys, color=color, lw=2.6, solid_capstyle="round", zorder=3)
    for x, y in (points[0], points[-1]):
        ax.add_patch(Circle((x, y), 0.35, fc=color, ec=color, zorder=5))


def flag(x, y, plus, side="right"):
    """A short wire to the + rail or the - rail of the breadboard."""
    color = PWR if plus else GND
    end = x + 3 if side == "right" else x - 3
    wire(color, (x, y), (end, y))
    left = end if side == "right" else end - 6.4
    ax.add_patch(FancyBboxPatch((left, y - 0.9), 6.4, 1.8, boxstyle="round,pad=0,rounding_size=0.5",
                                fc=color, ec=color, zorder=4))
    text(left + 3.2, y, "+ rail" if plus else "- rail", 8, "white", weight="bold")


def pin_y(number):
    """Height of a Pico pin. Pins 1-20 go down the left, 21-40 go up the right."""
    row = number - 1 if number <= 20 else 40 - number
    return 66 - row * 2.6


def hookup():
    global ax
    fig, ax = plt.subplots(figsize=(14, 11))
    ax.set_xlim(-3, 108)
    ax.set_ylim(-9, 80)
    ax.set_aspect("equal")
    ax.axis("off")
    text(52, 78, "Simon Kit - Hookup Diagram", 17, weight="bold")

    # ---- Pico
    box(46, 14, 16, 55, "#cfe0f5")
    box(51, 67, 6, 4, "#b8bec8", "USB", 8)
    text(54, 44, "Raspberry Pi\nPico", 13, weight="bold")
    names = {1: "GP0", 11: "GP8", 12: "GP9", 14: "GP10", 15: "GP11",
             16: "GP12", 17: "GP13", 19: "GP14", 20: "GP15",
             38: "GND", 39: "VSYS"}
    for number in range(1, 41):
        left = number <= 20
        x = 46 if left else 62
        ax.add_patch(Circle((x, pin_y(number)), 0.45, fc="#d4a017", ec=EDGE, lw=0.6, zorder=5))
        if number in names:
            text(x + 1 if left else x - 1, pin_y(number),
                 "{} ({})".format(names[number], number) if left
                 else "({}) {}".format(number, names[number]),
                 7.5, ha="left" if left else "right")

    # ---- NeoPixel ring
    box(4, 55, 18, 16, "#cdece6")
    text(11, 63, "24-pixel\nNeoPixel\nring", 11, weight="bold")
    text(21, 69, "5V", ha="right")
    text(21, pin_y(1), "DI", ha="right")
    text(21, 58, "GND", ha="right")
    flag(22, 69, True)
    flag(22, 58, False)
    wire("#e07b00", (22, pin_y(1)), (46, pin_y(1)))
    box(30, pin_y(1) - 1.1, 8, 2.2, "#e8d3a2", "330 ohm", 8)

    # ---- amplifier, pins in the order printed on the board
    box(4, 14.5, 18, 24, "#e6d8f5")
    text(11, 27, "MAX98357A\nI2S amplifier", 11, weight="bold")
    amp = {"LRC": 35.5, "BCLK": 32.5, "DIN": 29.0, "GAIN": 25.5,
           "SD": 22.5, "GND": 19.5, "Vin": 16.5}
    for name, y in amp.items():
        text(21, y, name, ha="right")
    wire("#1d6fd0", (22, amp["BCLK"]), (29, amp["BCLK"]), (32, pin_y(11)), (46, pin_y(11)))
    wire("#d4b000", (22, amp["LRC"]), (27, amp["LRC"]), (33, pin_y(12)), (46, pin_y(12)))
    wire("#1c8a34", (22, amp["DIN"]), (31, amp["DIN"]), (35, pin_y(14)), (46, pin_y(14)))
    wire("#7a3fc0", (22, amp["GAIN"]), (31, amp["GAIN"]), (35, pin_y(15)), (46, pin_y(15)))
    text(26, amp["SD"], "no wire", 8, "#777777", ha="left")
    flag(22, amp["GND"], False)
    flag(22, amp["Vin"], True)
    text(31, 39.5, "The LRC and BCLK wires cross!", 9, "#b00000", weight="bold")

    # ---- speaker
    box(-2.5, 23, 3.5, 8, "#dddddd")
    text(-0.7, 34.5, "Speaker\n4 or 8 ohm\n3 W", 8)
    wire("#8a5a2b", (1, 29), (4, 29))
    wire(GND, (1, 25), (4, 25))

    # ---- buttons
    def button(x, y, color, label, pin_on_right):
        box(x, y - 2.4, 13, 4.8, "#f4f4f4")
        ax.add_patch(Circle((x + 6.5, y), 1.9, fc=color, ec=EDGE, lw=1.2, zorder=4))
        text(x + 6.5, y - 3.7, label, 9, weight="bold")
        flag(x + 13 if not pin_on_right else x, y, False, "right" if not pin_on_right else "left")

    # All four buttons use pins on the left side of the Pico. Red and green
    # sit to the left, and blue and yellow run under the Pico to the right.
    button(14, 8, "#d42020", "RED button (top left, in ring)", True)
    wire("#d42020", (27, 8), (32, 8), (32, pin_y(16)), (46, pin_y(16)))
    button(14, 0, "#1c8a34", "GREEN button (top right, in ring)", True)
    wire("#1c8a34", (27, 0), (36, 0), (36, pin_y(17)), (46, pin_y(17)))
    button(80, 8, "#1d4fd0", "BLUE button (bottom right, in ring)", False)
    wire("#1d4fd0", (46, pin_y(19)), (40, pin_y(19)), (40, 8), (80, 8))
    button(80, 0, "#e8b400", "YELLOW button (bottom left, in ring)", False)
    wire("#e8b400", (46, pin_y(20)), (43, pin_y(20)), (43, 0), (80, 0))

    # ---- power
    flag(62, pin_y(39), True)
    flag(62, pin_y(38), False)
    text(91, 73, "Power", 12, weight="bold")
    box(72, 40, 14, 12, "#ffe9b8", "3 x AA\nbattery box\n4.5 V", 10)
    text(74, 50.4, "+", 13, PWR, weight="bold")
    text(74, 41.6, "-", 15, GND, weight="bold")
    flag(86, 41.6, False)
    box(92, 54, 9, 5, "#ffffff", "ON / OFF\nswitch", 8)
    wire(PWR, (74, 52), (74, 56.5), (92, 56.5))
    box(92, 63, 9, 5, "#ffffff")
    ax.add_patch(plt.Rectangle((92.6, 66.6), 7.8, 1.2, color=GND, zorder=4))
    text(96.5, 64.8, "diode\n1N5817", 8)
    wire(PWR, (96.5, 59), (96.5, 63))
    wire(PWR, (96.5, 68), (96.5, 70.5), (90, 70.5))
    text(101.8, 67.2, "stripe", 8, ha="left")
    flag(90, 70.5, True, "left")
    box(80, 27, 10, 8, "#dfe8ff", "470 uF\ncapacitor", 9)
    flag(90, 33, True)
    flag(90, 29, False)

    text(52, -7.2, "Every '+ rail' is one connection, and every '- rail' is one connection: "
         "use the two long rails of the breadboard.", 10)
    for ext in ("svg", "png"):
        fig.savefig(os.path.join(OUT_DIR, "hookup." + ext), dpi=130,
                    bbox_inches="tight", facecolor="white")
    plt.close(fig)


# ----------------------------------------------------------------- schematic

def label(d, x, y, words, size=10, halign="center", color="#111111"):
    d += elm.Label().at((x, y)).label(words, fontsize=size, halign=halign,
                                      valign="center", color=color)


def line(d, *points):
    for a, b in zip(points, points[1:]):
        d += elm.Line().at(a).to(b)


def vsys(d, x, y):
    d += elm.Vdd().at((x, y)).label("VSYS", fontsize=9)


def ground(d, x, y):
    d += elm.Ground().at((x, y))


def schematic():
    d = schemdraw.Drawing(show=False)
    d.config(fontsize=10, lw=1.6)

    # ---- U1, the Pico: a rectangle with named and numbered pins
    d += elm.Rect(corner1=(0, -15), corner2=(6, 5), fill="#eef3fb").at((0, 0)).theta(0)
    label(d, 3, -2.5, "U1\nRaspberry Pi Pico", 12)
    pins = {}

    def pin(name, number, y, right):
        x0, x1 = (6, 7.2) if right else (0, -1.2)
        line(d, (x0, y), (x1, y))
        label(d, x0 + (-0.2 if right else 0.2), y, name, 9, "right" if right else "left")
        label(d, (x0 + x1) / 2, y + 0.28, str(number), 8)
        pins[name] = (x1, y)

    pin("GP0", 1, 3.5, True)
    pin("GP8", 11, 1.0, True)
    pin("GP9", 12, -0.2, True)
    pin("GP10", 14, -1.4, True)
    pin("GP11", 15, -2.6, True)
    pin("GP12", 16, -6.0, True)
    pin("GP13", 17, -8.2, True)
    pin("GP14", 19, -10.4, True)
    pin("GP15", 20, -12.6, True)
    pin("VSYS", 39, 3.5, False)
    pin("GND", 38, -13.5, False)
    label(d, 3, -14.3, "GND pins 3, 8, 13, 18, 23, 28, 33 are the same net", 7)
    ground(d, *pins["GND"])

    # ---- power
    y = 8.5
    d += elm.Battery().at((-12, y - 4)).up().length(4)
    label(d, -12.8, y - 2, "BT1\n3 x AA\n4.5 V", 10, "right")
    ground(d, -12, y - 4)
    d += elm.Switch().at((-12, y)).right().length(3).label("SW1 power", "top")
    d += elm.Schottky().at((-9, y)).right().length(3).label("D1 1N5817", "top")
    line(d, (-6, y), (-2.6, y), (-2.6, 3.5), pins["VSYS"])
    d += elm.Dot().at((-4.6, y))
    vsys(d, -4.6, y)
    d += elm.Capacitor(polar=True).at((-4.6, y)).down().length(3)
    label(d, -5.3, y - 1.5, "C1\n470 uF", 10, "right")
    ground(d, -4.6, y - 3)

    # ---- data to the ring
    d += elm.Resistor().at(pins["GP0"]).right().length(3).label("R1 330", "top")
    line(d, (10.2, 3.5), (11, 3.5), (11, 9), (12, 9))

    # ---- the ring: 24 WS2812B pixels in a chain
    def pixel(x, name):
        d.add(elm.Rect(corner1=(x, 7.8), corner2=(x + 2.6, 10.2), fill="#e3f4f0").at((0, 0)).theta(0))
        label(d, x + 1.3, 9.6, name, 11)
        label(d, x + 1.3, 8.3, "WS2812B", 8)
        label(d, x + 0.15, 9, "DI", 8, "left")
        label(d, x + 2.45, 9, "DO", 8, "right")
        line(d, (x + 1.3, 10.2), (x + 1.3, 10.7))
        vsys(d, x + 1.3, 10.7)
        line(d, (x + 1.3, 7.8), (x + 1.3, 7.4))
        ground(d, x + 1.3, 7.4)

    for x, name in ((12, "LED1"), (16, "LED2"), (20, "LED3"), (26, "LED24")):
        pixel(x, name)
    line(d, (14.6, 9), (16, 9))
    line(d, (18.6, 9), (20, 9))
    line(d, (22.6, 9), (23.4, 9))
    line(d, (25.2, 9), (26, 9))
    label(d, 24.3, 9, ". . .", 14)
    label(d, 20.3, 12.6, "24-pixel NeoPixel ring (LED4 to LED23 are wired the same way)", 11)

    # ---- U2, the amplifier module
    d += elm.Rect(corner1=(12, -4.4), corner2=(17, 2.6), fill="#f1eafa").at((0, 0)).theta(0)
    label(d, 14.9, -0.6, "U2\nMAX98357A\nI2S amplifier\nmodule", 10)
    for name, y in (("BCLK", 1.6), ("LRC", 0.4), ("DIN", -0.8), ("GAIN", -2.0), ("SD", -3.2)):
        label(d, 12.2, y, name, 9, "left")
    for pico, x, y in (("GP8", 9.0, 1.6), ("GP9", 9.6, 0.4),
                       ("GP10", 10.2, -0.8), ("GP11", 10.8, -2.0)):
        line(d, pins[pico], (x, pins[pico][1]), (x, y), (12, y))
    line(d, (11.2, -3.2), (12, -3.2))
    label(d, 11.1, -3.2, "NC", 8, "right")
    line(d, (14.5, 2.6), (14.5, 3.2))
    vsys(d, 14.5, 3.2)
    label(d, 14.5, 2.3, "VIN", 9)
    line(d, (14.5, -4.4), (14.5, -4.9))
    ground(d, 14.5, -4.9)
    label(d, 14.5, -4.1, "GND", 9)
    label(d, 16.8, 0.4, "OUT+", 9, "right")
    label(d, 16.8, -1.6, "OUT-", 9, "right")
    line(d, (17, 0.4), (19.5, 0.4), (19.5, -0.35))
    d += elm.Speaker().at((19.5, -0.35)).right()
    line(d, (17, -1.6), (19.5, -1.6), (19.5, -0.85))
    label(d, 22.5, -0.6, "LS1\n4-8 ohm 3 W", 10, "left")

    # ---- the four buttons
    buttons = (("GP12", "SW2 RED"), ("GP13", "SW3 GREEN"),
               ("GP14", "SW4 BLUE"), ("GP15", "SW5 YELLOW"))
    for index, (name, words) in enumerate(buttons):
        x, y = pins[name]
        line(d, (x, y), (9, y))
        d += elm.Button().at((9, y)).right().length(3)
        label(d, 12.4, y + 0.55, words, 10, "left")
        line(d, (12, y), (16, y))
        ground(d, 16, y)

    label(d, 7, 14.6, "Simon Kit - Schematic", 18)
    label(d, 7, 13.8, "All VSYS symbols are one net. All ground symbols are one net.", 10)

    for ext in ("svg", "png"):
        d.save(os.path.join(OUT_DIR, "schematic." + ext), transparent=False, dpi=130)


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    hookup()
    schematic()
    print("wrote hookup and schematic to", OUT_DIR)
