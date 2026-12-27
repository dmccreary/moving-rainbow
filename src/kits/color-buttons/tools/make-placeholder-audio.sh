#!/usr/bin/env bash
# Make computer-voice stand-ins with the macOS "say" command, for any sound
# that does not exist yet. It never replaces a file, so your own recordings
# are safe. Apple's system voices are for personal, non-commercial use, so
# don't publish these files.
#
#   tools/make-placeholder-audio.sh
#   VOICE=Daniel tools/make-placeholder-audio.sh

set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

VOICE="${VOICE:-Samantha}"
mkdir -p sounds

speak() {
    local file="sounds/$1.wav"
    if [[ -f "$file" ]]; then
        echo "  kept $file"
        return
    fi
    say -v "$VOICE" -r 160 -o "$file" --file-format=WAVE \
        --data-format=LEI16@16000 "$2"
    echo "  made $file"
}

speak hello   "Hi there!"
speak red     "Red!"
speak green   "Green!"
speak blue    "Blue!"
speak yellow  "Yellow!"
speak yay     "Yay!"
speak colors  "Colors."
speak music   "Music."
speak rainbow "Rainbow."
speak firefly "Firefly."

du -ch sounds/*.wav | tail -1
