# Simon Kit

A memory game in a box: a 24-pixel NeoPixel ring, four buttons inside the ring (red,
green, blue, yellow), a MAX98357A amplifier with a speaker, and a power
switch. Full documentation, the hookup diagram and the schematic are in the
[Open Study Buddy](https://dmccreary.github.io/open-study-buddy/kits/simon/)
book (`open-study-buddy/docs/kits/simon/`).

**Not yet tested on hardware.**

| File | What it does |
|------|--------------|
| `config.py` | Every pin number and setting |
| `speaker.py` | Plays notes and WAV files |
| `01` to `05` | Test one part at a time |
| `06-simon-game.py` | The game (saved on the Pico as `main.py`) |
| `tools/` | Make or convert the voice sounds |
| `recordings/` | Put your QuickTime recordings here |
| `circuit-diagram.py` | Draws the diagrams on a computer (not for the Pico) |
| `upload-code.sh` | Copies everything to the Pico |

## Power budget

Three AA cells through a diode give about 4.2 V. At `BRIGHTNESS = 0.2` a full
white ring draws about 0.3 A, and the game usually lights far less. The
amplifier takes short peaks of a few hundred mA at high volume, so put a
470 uF capacitor across VSYS and GND.
