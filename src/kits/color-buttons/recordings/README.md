# Your voice recordings

Record with QuickTime Player (File > New Audio Recording) and save each
one in this folder with one of these names. A familiar voice is the best
one for a small child. Keep each clip short.

| File name | What to say |
|-----------|-------------|
| `hello.m4a` | "Hi there!" |
| `red.m4a` | "Red!" |
| `green.m4a` | "Green!" |
| `blue.m4a` | "Blue!" |
| `yellow.m4a` | "Yellow!" |
| `yay.m4a` | "Yay!" |
| `colors.m4a` | "Colors." |
| `music.m4a` | "Music." |
| `rainbow.m4a` | "Rainbow." |
| `firefly.m4a` | "Firefly." |

Then run `../tools/convert-recordings.sh`. You can record only some of them.

## Or record all ten at once

Read [session-script.md](session-script.md) with two seconds of silence
between lines, save it here as `session.m4a`, then run
`python3 tools/split-session.py` from the `color-buttons` folder.
