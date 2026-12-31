"""Start and stop the Twitch stream and the YouTube recording in OBS."""

from adafruit_hid.keycode import Keycode


def chord(key):
    """Tap Ctrl+Alt+Shift+key, the OBS hotkeys for outputs."""
    mods = [Keycode.CONTROL, Keycode.ALT, Keycode.SHIFT]
    return mods + [key, 0.1, -key] + [-mod for mod in mods]


BLANK = (0x000000, "", [])

app = {
    "name": "OBS Start/Stop",
    "macros": [
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row: start ----------
        (0x008000, "Live", chord(Keycode.S)),
        (0x008000, "Rec", chord(Keycode.R)),
        (0x008000, "Both", chord(Keycode.S) + [0.3] + chord(Keycode.R)),
        # 2nd row ----------
        BLANK,
        (0xFF8C00, "Pause", chord(Keycode.P)),
        BLANK,
        # 3rd row ----------
        BLANK,
        BLANK,
        BLANK,
        # 4th row: stop ----------
        (0xFF0000, "EndLiv", chord(Keycode.X)),
        (0xFF0000, "EndRec", chord(Keycode.T)),
        BLANK,
    ],
}
