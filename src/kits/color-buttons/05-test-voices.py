# Lab 05: Test the Voice Recordings
# Filename: 05-test-voices.py
# Version: 1.1.0
#
# Plays every recording in the sounds folder, and says which ones are
# missing. The toy works without them: you just hear the notes.
# Not yet tested on hardware.

from utime import sleep
from speaker import Speaker
import config

VERSION = "1.1.0"
print("05-test-voices.py version", VERSION)
print("config.py version", getattr(config, "VERSION", "unknown"))

SOUNDS = ("hello", "red", "green", "blue", "yellow", "yay",
          "colors", "music", "rainbow", "firefly")

speaker = Speaker()
problems = 0
for name in SOUNDS:
    print(name)
    if not speaker.play_wav("sounds/{}.wav".format(name)):
        problems += 1
    sleep(0.6)
print("Done. {} sounds, {} problem(s).".format(len(SOUNDS), problems))
