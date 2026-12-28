#!/usr/bin/env bash
# Turn QuickTime recordings into the WAV files the game plays.
#
#   recordings/red.m4a  ->  sounds/red.wav
#
# Each sound becomes mono 16-bit audio at 16000 samples per second. With
# ffmpeg installed, the quiet parts at both ends are also cut off and every
# sound is made about equally loud. Without it, the Mac's own afconvert
# only changes the format.
#
# It replaces sounds/NAME.wav every time, so to redo a sound, record it
# again and run this again.

set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
mkdir -p recordings sounds

NAMES=(hello red green blue yellow yay colors music rainbow firefly)
TRIM="silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.05"
made=0
missing=()

for name in "${NAMES[@]}"; do
    source=""
    for ext in m4a mov aifc aiff wav mp3; do
        if [[ -f "recordings/$name.$ext" ]]; then
            source="recordings/$name.$ext"
            break
        fi
    done
    if [[ -z "$source" ]]; then
        missing+=("$name")
        continue
    fi

    out="sounds/$name.wav"
    if command -v ffmpeg >/dev/null 2>&1; then
        # cut the bass, which makes a small speaker crackle
        filters="highpass=f=350,highpass=f=350,$TRIM,areverse,$TRIM,areverse"
        # how loud is the loudest moment? bring it up to -6 dB
        peak=$(ffmpeg -hide_banner -nostats -i "$source" \
                   -af "$filters,volumedetect" -f null - 2>&1 |
               awk '/max_volume/ {print $5}')
        gain=$(awk -v peak="${peak:--6}" 'BEGIN {printf "%.1f", -6 - peak}')
        ffmpeg -hide_banner -loglevel error -y -i "$source" \
            -af "$filters,volume=${gain}dB" \
            -ac 1 -ar 16000 -c:a pcm_s16le -map_metadata -1 "$out"
    else
        afconvert -f WAVE -d LEI16@16000 -c 1 "$source" "$out"
    fi
    echo "  made $out from $source"
    made=$((made + 1))
done

echo "Converted $made recording(s)."
if (( ${#missing[@]} )); then
    echo "No recording yet for: ${missing[*]}"
fi
du -ch sounds/*.wav 2>/dev/null | tail -1 || true
