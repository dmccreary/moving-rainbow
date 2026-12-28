#!/usr/bin/env python3
"""Cut one long recording of all ten words into the toy's sound files.
Version: 1.2.0

Read recordings/session-script.md aloud with a two second pause between
lines, and save the recording as recordings/session.m4a. Then run, from the
color-buttons folder:

    python3 tools/split-session.py

It writes sounds/hello.wav and the other nine (mono, 16-bit, 48000 samples
per second), trimmed and made about equally loud. With ffmpeg it also cuts
the bass below 350 Hz, which makes a small speaker crackle. This runs on your
computer, not on the Pico. It uses ffmpeg, or the Mac's own afconvert.
"""

import argparse
import math
import shutil
import subprocess
import sys
import tempfile
import wave
from array import array
from pathlib import Path

VERSION = "1.2.0"
NAMES = ("hello", "red", "green", "blue", "yellow", "yay",
         "colors", "music", "rainbow", "firefly")
RATE = 48000
FRAME = RATE // 50          # 20 ms
KEEP = RATE // 10           # quiet left before and after each word
SHORTEST_SOUND = 0.15       # seconds; anything shorter is a click or a bump
PEAK = 32767 * 10 ** (-6 / 20)      # loudest moment of each file: -6 dB

KIT = Path(__file__).resolve().parent.parent


def load(path):
    """Return the recording as 48000 Hz mono samples."""
    with tempfile.TemporaryDirectory() as folder:
        out = str(Path(folder) / "session.wav")
        if shutil.which("ffmpeg"):
            command = ["ffmpeg", "-loglevel", "error", "-i", str(path),
                       "-af", "highpass=f=350,highpass=f=350", "-ac", "1", "-ar", str(RATE),
                       "-c:a", "pcm_s16le", out]
        else:
            command = ["afconvert", "-f", "WAVE", "-d", "LEI16@48000",
                       "-c", "1", str(path), out]
        subprocess.run(command, check=True)
        with wave.open(out, "rb") as f:
            samples = array("h", f.readframes(f.getnframes()))
    if sys.byteorder == "big":
        samples.byteswap()
    return samples


def loudness(samples):
    """The level of each 20 ms frame, in dB."""
    levels = []
    for start in range(0, len(samples) - FRAME + 1, FRAME):
        frame = samples[start:start + FRAME]
        power = sum(s * s for s in frame) / FRAME
        levels.append(10 * math.log10(power + 1))
    return levels


def find_words(levels, min_pause, threshold=None):
    """Return (first frame, end frame) for each stretch of speech."""
    if threshold is None:
        ordered = sorted(levels)
        room = ordered[len(ordered) // 10]            # the quiet room
        voice = ordered[len(ordered) * 98 // 100]     # your loud parts
        threshold = max(room + 10, voice - 30)
    gap = int(min_pause * 50)
    found = []
    for i, level in enumerate(levels):
        if level < threshold:
            continue
        if found and i - found[-1][1] < gap:
            found[-1][1] = i + 1        # a short breath: same word
        else:
            found.append([i, i + 1])
    return [(a, b) for a, b in found if (b - a) / 50 >= SHORTEST_SOUND]


def save(path, samples):
    loudest = max(1, max(abs(s) for s in samples))
    out = array("h", (int(s * PEAK / loudest) for s in samples))
    fade = RATE // 100
    for i in range(min(fade, len(out) // 2)):
        out[i] = out[i] * i // fade
        out[-1 - i] = out[-1 - i] * i // fade
    if sys.byteorder == "big":
        out.byteswap()
    with wave.open(str(path), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes(out.tobytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("recording", nargs="?", type=Path,
                        default=KIT / "recordings" / "session.m4a")
    parser.add_argument("--out", type=Path, default=KIT / "sounds")
    parser.add_argument("--pause", type=float, default=0.8,
                        help="shortest silence between words, in seconds")
    parser.add_argument("--threshold", type=float,
                        help="level in dB that counts as speech")
    args = parser.parse_args()

    print("split-session.py version", VERSION)
    if not args.recording.is_file():
        sys.exit("Cannot find {}".format(args.recording))

    samples = load(args.recording)
    parts = find_words(loudness(samples), args.pause, args.threshold)
    for number, (a, b) in enumerate(parts, 1):
        print("  part {}: starts at {:5.1f} s, lasts {:.1f} s".format(
            number, a / 50, (b - a) / 50))
    if len(parts) != len(NAMES):
        sys.exit("Found {} words but need {}. Nothing was written.\n"
                 "Too many? Record again with shorter breaths, or use "
                 "--pause 1.6\nToo few? Pause longer, or use --pause 0.8"
                 .format(len(parts), len(NAMES)))

    args.out.mkdir(parents=True, exist_ok=True)
    for name, (a, b) in zip(NAMES, parts):
        clip = samples[max(0, a * FRAME - KEEP):b * FRAME + KEEP]
        save(args.out / (name + ".wav"), clip)
        print("  made {}.wav ({:.1f} s)".format(name, len(clip) / RATE))


if __name__ == "__main__":
    main()
