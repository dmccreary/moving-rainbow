# Lab 04: Test the Speaker
# Filename: 04-test-speaker.py
# Version: 1.4.0
#
# Plays the four game notes, then the same note quiet, medium and loud.
# No sound? Check that BCLK is on GP18 and LRC is on GP19, that VIN is on
# 3V3(OUT), and that nothing is connected to the amplifier's SD pin.
# Not yet tested on hardware.

from utime import sleep
from speaker import Speaker
import config

VERSION = "1.4.0"
print("04-test-speaker.py version", VERSION)
print("config.py version", getattr(config, "VERSION", "unknown"))

speaker = Speaker()

print("The four color notes")
for name, freq in (("red", 659), ("green", 784),
                   ("blue", 523), ("yellow", 1047)):
    print(" ", name, freq, "Hz")
    speaker.play(speaker.note(freq), 300)
    sleep(0.2)

print("Quiet, medium, loud")
for volume in (15, 30, 40):
    speaker.volume = volume
    print("  volume", volume)
    speaker.play(speaker.note(784), 400)
    sleep(0.3)
print("Done")
