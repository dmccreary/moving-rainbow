# Your voice recordings

Record with QuickTime Player (File > New Audio Recording) and save each
one in this folder with one of these names:

| File name | What to say |
|-----------|-------------|
| `match.m4a` | "Match the pattern of colors and sounds." |
| `great-job.m4a` | "Great job!" |
| `good-job.m4a` | "Good job!" |
| `amazing.m4a` | "Amazing!" |
| `you-won.m4a` | "Hooray! You WON!" |
| `try-again.m4a` | "Try again!" |

Then run `../tools/convert-recordings.sh`.

## Or record all six at once

Read the six sentences in the order above, with two seconds of silence
between them. Save the recording here as `session.m4a`, then run this from
the `simon` folder:

    python3 tools/split-session.py
