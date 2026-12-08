#!/usr/bin/env python3
"""Generate the wiring diagram for the Halloween 60-Pixel Costume Kit.

Uses schemdraw to draw how the 60-pixel NeoPixel strip and the one push
button connect to the Raspberry Pi Pico, and how the whole costume is
powered from a USB battery pack (power bank) instead of a battery holder.

Pin map (from src/kits/halloween-60-button/config.py and the wiring notes
in 02-probe.py):
    NeoPixel strip DIN .............. GP0  (pin 1)
    NeoPixel strip +5V .............. VBUS (pin 40)
    NeoPixel strip GND .............. GND  (pin 38)
    Push button ...................... GP15 (pin 20) to GND (pin 18)

The button uses the Pico's internal PULL_UP resistor, so its other leg
goes straight to GND -- no external resistor needed. There is no power
switch or battery holder in this kit: a USB power bank plugs straight
into the Pico's USB connector and supplies VBUS (about 5 V), which also
feeds the strip. Everything shares one common ground.

Outputs circuit-diagram.svg and circuit-diagram.png into
docs/kits/halloween-60-button/img/.

Run:  python3 circuit-diagram.py
"""

import os
import schemdraw
import schemdraw.elements as elm
from schemdraw.elements import intcircuits as ic

# ---- colors -----------------------------------------------------------------
PICO_FILL = "#cfe0f5"    # light blue
NEO_FILL = "#cdece6"     # light teal
BANK_FILL = "#f6d9b0"    # light amber-tan (power bank)
EDGE = "#1b2536"
LBL = "#111111"          # dark text on light fills
DATA = "#cc7a00"    # amber - data / signal wires
PWR = "#c81e1e"     # red   - power (VBUS / +5V)
GND = "#222222"     # black - ground

OUT_DIR = os.path.normpath(os.path.join(
    os.path.dirname(__file__),
    "..", "..", "..", "docs", "kits", "halloween-60-button", "img",
))
os.makedirs(OUT_DIR, exist_ok=True)


def build():
    d = schemdraw.Drawing()
    d.config(fontsize=12, lw=2)

    # ------------------------------------------------------------------- Pico
    pico = ic.Ic(
        pins=[
            ic.IcPin(name="GP0", side="right", slot="2/2"),
            ic.IcPin(name="GP15", side="right", slot="1/2"),
            ic.IcPin(name="VBUS", side="left", slot="2/2"),
            ic.IcPin(name="GND", side="left", slot="1/2"),
        ],
        edgepadW=2.2, edgepadH=0.8, pinspacing=1.8, leadlen=0.9,
        label="Raspberry\nPi Pico",
        fill=PICO_FILL, color=EDGE, lblcolor=LBL,
    )
    d += pico

    PERIPH_X = 9.5   # x column for the strip on the right

    # -------------------------------------------------------- NeoPixel strip
    # Lifted above the Pico; power & ground exit over the top to the left.
    neo = ic.Ic(
        pins=[
            ic.IcPin(name="V5", side="left", slot="3/3"),
            ic.IcPin(name="DIN", side="left", slot="2/3"),
            ic.IcPin(name="GNDN", side="left", slot="1/3"),
        ],
        edgepadW=2.1, edgepadH=0.6, pinspacing=1.3, leadlen=0.9,
        label="60-pixel\nNeoPixel strip\n(WS2812B)",
        fill=NEO_FILL, color=EDGE, lblcolor=LBL,
    ).anchor("V5").at((PERIPH_X, pico.GP0[1] + 3.4))
    d += neo

    GROUND_Y = -2.4
    PWR_Y = neo.V5[1] + 1.6           # red power bus, above the strip
    BATT_X = pico.VBUS[0] - 3.2       # far-left column: power input + shared ground
    LEFT_X = BATT_X                   # rail starts here
    NGND_Y = neo.GNDN[1]

    # ---- the USB power bank: a block, not a battery symbol -------------------
    # No power switch and no battery holder in this kit -- a USB power bank
    # plugs straight into the Pico's own USB connector.
    # NOTE: this block is placed right after `pico`/`neo`, before any other
    # wires or dots are added. Anchoring it via a named RIGHT-side pin, or
    # placing it after many other elements are already in the drawing,
    # mis-renders the pin name labels (a schemdraw quirk) -- placing it here
    # with its own default anchor, then reading the pin points back
    # afterward (same pattern as `pico`/`neo` above), renders correctly.
    bank = ic.Ic(
        pins=[
            ic.IcPin(name="OUT5V", side="right", slot="2/2"),
            ic.IcPin(name="OUTGND", side="right", slot="1/2"),
        ],
        edgepadW=1.9, edgepadH=0.7, pinspacing=1.4, leadlen=0.8,
        label="USB power\nbank",
        fill=BANK_FILL, color=EDGE, lblcolor=LBL,
    ).at((BATT_X - 4.5, PWR_Y - 3.0))
    d += bank

    # ============================ data / signal wires (amber) ===============
    d += elm.Wire("|-", arrow="->").at(pico.GP0).to(neo.DIN).color(DATA).label(
        "GP0 → DIN", "top", ofst=0.15, color=DATA, fontsize=11)

    # ---- push button: GP15 -> button -> ground rail -------------------------
    d += elm.Line().at(pico.GP15).right(1.6).color(DATA)
    d += elm.Button().down().color(DATA).label(
        "Push button", "right", ofst=0.2, fontsize=10)
    d += elm.Line().down().toy(GROUND_Y).color(GND)
    btn_gnd_x = d.here[0]

    # ============================ ground rail (black) ========================
    rail_left = (LEFT_X, GROUND_Y)
    rail_right = (btn_gnd_x + 0.4, GROUND_Y)
    d += elm.Line().at(rail_left).to(rail_right).color(GND).linewidth(3)
    d += elm.Ground().at((pico.GND[0] - 1.2, GROUND_Y)).color(GND)

    # Pico GND -> down the left side into the rail
    d += elm.Wire("|-").at(pico.GND).to((pico.GND[0], GROUND_Y)).color(GND)
    d += elm.Dot().at((pico.GND[0], GROUND_Y)).color(GND)
    # push-button ground tap already meets the rail
    d += elm.Dot().at((btn_gnd_x, GROUND_Y)).color(GND)

    # NeoPixel GND: out the left, over the top of the Pico, down the far-left
    # column where it joins the power bank's ground on the way to the rail.
    d += elm.Line().at(neo.GNDN).tox(BATT_X).color(GND)
    d += elm.Line().at((BATT_X, NGND_Y)).toy(GROUND_Y).color(GND)
    d += elm.Dot().at((BATT_X, GROUND_Y)).color(GND)
    d += elm.Dot().at((BATT_X, NGND_Y)).color(GND)

    # ============================ power (red) ================================
    # Input power is at the TOP: the USB power bank sits in the far-left
    # column and feeds the power bus. The bus runs across the top to the
    # Pico's VBUS and the NeoPixel +5V.
    d += elm.Dot().at((BATT_X, PWR_Y)).color(PWR)
    d += elm.Line().at((BATT_X, PWR_Y)).tox(neo.V5[0]).color(PWR).label(
        "VBUS  (+5 V from USB)", "top", ofst=0.15, color=PWR, fontsize=11)
    # VBUS tap up to the bus
    d += elm.Wire("|-").at(pico.VBUS).to((pico.VBUS[0], PWR_Y)).color(PWR)
    d += elm.Dot().at((pico.VBUS[0], PWR_Y)).color(PWR)
    d += elm.Dot().at(pico.VBUS).color(PWR)
    # NeoPixel +5V tap down to the bus
    d += elm.Wire("-|").at((neo.V5[0], PWR_Y)).to(neo.V5).color(PWR)
    d += elm.Dot().at(neo.V5).color(PWR)

    # power bank leads: +5V up to the bus, ground down to the ground net
    d += elm.Wire("-|").at(bank.OUT5V).to((BATT_X, PWR_Y)).color(PWR)
    d += elm.Wire("-|").at(bank.OUTGND).to((BATT_X, NGND_Y)).color(GND)

    # ----------------------------------------------------------- legend
    # Top-left, above the power bus, so it stays clear of the wiring.
    lx, ly = BATT_X - 2.6, PWR_Y + 2.6
    d += elm.Label().at((lx - 0.2, ly + 0.8)).label(
        "Wire colors", halign="left", fontsize=11, color=LBL)
    for clr, txt in ((PWR, "Power (+5 V)"),
                     (DATA, "Data / signal"),
                     (GND, "Ground (GND)")):
        d += elm.Line().at((lx, ly)).right(1.0).color(clr).label(
            txt, "right", ofst=0.12, fontsize=10, color=LBL)
        ly -= 0.7

    # ----------------------------------------------------------- title
    d += elm.Label().at((((lx + 2) + rail_right[0]) / 2, PWR_Y + 4.4)).label(
        "Halloween 60-Pixel Costume Kit — Wiring Diagram", fontsize=15, color="#111111")

    return d


def main():
    d = build()
    svg_path = os.path.join(OUT_DIR, "circuit-diagram.svg")
    png_path = os.path.join(OUT_DIR, "circuit-diagram.png")
    d.save(svg_path, transparent=False)
    d.save(png_path, transparent=False)
    print("wrote", svg_path)
    print("wrote", png_path)


if __name__ == "__main__":
    main()
