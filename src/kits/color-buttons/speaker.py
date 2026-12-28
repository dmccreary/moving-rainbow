# Speaker driver for the MAX98357A I2S amplifier
# Filename: speaker.py
# Version: 1.1.0
#
# Plays notes and WAV recordings. Based on the speaker.py of the Animal
# Sounds kit in Open Study Buddy.

import math
import struct
import time
from array import array
from machine import I2S, Pin, freq

import config

BUFFER_BYTES = 12288     # the I2S driver holds 128 ms of sound
CHUNK_MS = 20            # the size of one piece of a note
WAV_BLOCK = 1024         # bytes read from a recording at a time (about 11 ms)


class Note:
    """One musical note, worked out ahead of time so it can start at once.

    loop holds a whole number of waves, so it can be repeated with no click.
    attack is the same wave fading in, and release is it fading out."""

    def __init__(self, freq, volume):
        rate = config.SAMPLE_RATE
        cycles = max(1, round(freq * CHUNK_MS / 1000))
        count = round(cycles * rate / freq)
        peak = 32767 * volume / 100
        self.loop = array("h", bytes(count * 2))
        self.attack = array("h", bytes(count * 2))
        self.release = array("h", bytes(count * 2))
        for i in range(count):
            value = peak * math.sin(2 * math.pi * cycles * i / count)
            self.loop[i] = int(value)
            self.attack[i] = int(value * i / count)
            self.release[i] = int(value * (count - i) / count)
        self.ms = count * 1000 // rate


class Speaker:
    def __init__(self):
        freq(config.CPU_HZ)             # set this before starting I2S
        if config.GAIN_DB == 12:
            Pin(config.I2S_GAIN_PIN, Pin.OUT, value=0)
        else:
            Pin(config.I2S_GAIN_PIN, Pin.IN)     # floating is 9 dB
        self.volume = config.VOLUME
        self._ends_at = time.ticks_ms()
        self._leftover = 0              # parts of a millisecond not yet counted
        self.audio = I2S(config.I2S_ID,
                         sck=Pin(config.I2S_BCLK_PIN),
                         ws=Pin(config.I2S_LRC_PIN),
                         sd=Pin(config.I2S_DIN_PIN),
                         mode=I2S.TX, bits=16, format=I2S.MONO,
                         rate=config.SAMPLE_RATE, ibuf=BUFFER_BYTES)

    def note(self, freq):
        return Note(freq, self.volume)

    def write(self, samples):
        """Queue 16-bit samples. Returns once they are in the buffer."""
        now = time.ticks_ms()
        if time.ticks_diff(self._ends_at, now) < 0:
            self._ends_at = now
            self._leftover = 0
        # keep the remainder, or the count falls behind the real sound
        ms, self._leftover = divmod(
            len(samples) * 1000 + self._leftover, config.SAMPLE_RATE)
        self._ends_at = time.ticks_add(self._ends_at, ms)
        self.audio.write(samples)

    def queued_ms(self):
        """How much sound is still waiting to be heard."""
        return max(0, time.ticks_diff(self._ends_at, time.ticks_ms()))

    def wait(self):
        """Stand still until everything queued has been heard."""
        left = self.queued_ms()
        if left > 0:
            time.sleep_ms(left + 10)

    def play(self, note, ms):
        """Play a note for about ms milliseconds and wait for it to end."""
        self.write(note.attack)
        for _ in range(max(0, ms // note.ms - 2)):
            self.write(note.loop)
        self.write(note.release)
        self.wait()

    def play_wav(self, path, each_block=None):
        """Play a mono 16-bit WAV file. each_block() is called about 30
        times a second while it plays, to animate the lights.

        Returns False if the file is missing or is the wrong kind."""
        try:
            with open(path, "rb") as f:
                size = self._find_data(f)
                block = array("h", bytes(WAV_BLOCK))
                view = memoryview(block)
                while size > 1:
                    count = min(size, WAV_BLOCK) // 2
                    chunk = view[:count]
                    if f.readinto(chunk) != count * 2:
                        break
                    for i in range(count):
                        chunk[i] = chunk[i] * self.volume // 100
                    self.write(chunk)
                    size -= count * 2
                    if each_block:
                        each_block()
        except (OSError, ValueError) as error:
            print("Cannot play {}: {}".format(path, error))
            return False
        self.wait()
        return True

    def _find_data(self, f):
        """Skip to the sound in a WAV file. Returns its size in bytes."""
        head = f.read(12)
        if head[:4] != b"RIFF" or head[8:12] != b"WAVE":
            raise ValueError("not a WAV file")
        format_is_good = False
        while True:
            chunk = f.read(8)
            if len(chunk) != 8:
                raise ValueError("no sound in the file")
            size = struct.unpack("<I", chunk[4:])[0]
            if chunk[:4] == b"data":
                if not format_is_good:
                    raise ValueError("needs mono 16-bit at {} Hz".format(
                        config.SAMPLE_RATE))
                return size
            end = f.tell() + size + (size & 1)
            if chunk[:4] == b"fmt ":
                tag, channels, rate, _, _, bits = struct.unpack(
                    "<HHIIHH", f.read(16))
                format_is_good = (tag, channels, rate, bits) == (
                    1, 1, config.SAMPLE_RATE, 16)
            f.seek(end)
