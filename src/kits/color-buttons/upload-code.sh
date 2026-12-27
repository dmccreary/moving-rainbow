#!/usr/bin/env bash
# Upload the Color Buttons kit to a Raspberry Pi Pico with mpremote: the programs,
# the settings and the sounds. The toy is also saved as main.py, so it
# starts by itself when the power switch is turned on.
#
# Turn the box's power switch OFF before you plug in the USB cable, and
# quit Thonny first.
#
#   ./upload-code.sh
#   PORT=/dev/cu.usbmodem14301 ./upload-code.sh    # pick the port yourself

set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

MAIN_PROGRAM="06-color-buttons.py"

if ! command -v mpremote >/dev/null 2>&1; then
    echo "Error: mpremote is not installed. Run: pip install mpremote" >&2
    exit 1
fi

PORT="${PORT:-auto}"
if ! mpremote connect "$PORT" soft-reset >/dev/null 2>&1; then
    echo "Error: could not talk to the Pico. Is it plugged in? Is Thonny closed?" >&2
    exit 1
fi

echo "Uploading programs ..."
for f in [0-9]*.py config.py speaker.py; do
    mpremote connect "$PORT" fs cp "$f" ":$f"
done
mpremote connect "$PORT" fs cp "$MAIN_PROGRAM" :main.py

shopt -s nullglob
sounds=( sounds/*.wav )
shopt -u nullglob
if (( ${#sounds[@]} )); then
    echo "Uploading ${#sounds[@]} sound(s) ..."
    mpremote connect "$PORT" fs mkdir :sounds >/dev/null 2>&1 || true
    mpremote connect "$PORT" fs cp "${sounds[@]}" :sounds/
else
    echo "No sounds yet: the toy will play notes without talking."
    echo "See tools/convert-recordings.sh"
fi

mpremote connect "$PORT" reset
echo "Done. The toy is starting."
