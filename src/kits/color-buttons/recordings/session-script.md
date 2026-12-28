# Voice recording script

Start recording, wait two seconds, then read each line. Stay silent for two
seconds between lines. Don't read the numbers.

1. **Hi there!**

2. **Red!**

3. **Green!**

4. **Blue!**

5. **Yellow!**

6. **Yay!**

7. **Colors.**

8. **Music.**

9. **Rainbow.**

10. **Firefly.**

Stop recording. Save it in this folder as `session.m4a`, then run this from
the `color-buttons` folder:

    python3 tools/split-session.py

If you make a mistake, record the whole list again.
