"""Live controls for the "MikePapaSierra" OBS scene collection."""

from adafruit_hid.keycode import Keycode  # REQUIRED if using Keycode.* values


def chord(key):
    """Tap Ctrl+Alt+Shift+key. Plain F13-F24 do not work: Linux keyboard maps
    turn most of them into system keys that OBS does not recognize."""
    mods = [Keycode.CONTROL, Keycode.ALT, Keycode.SHIFT]
    return mods + [key, 0.1, -key] + [-mod for mod in mods]


app = {  # REQUIRED dict, must be named 'app'
    "name": "OBS Live",  # Application name
    "macros": [  # List of button macros...
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row: main views ----------
        (0x600080, "Title", chord(Keycode.KEYPAD_SEVEN)),
        (0x008000, "Desk", chord(Keycode.KEYPAD_EIGHT)),
        (0xFF0000, "Blur", chord(Keycode.KEYPAD_NINE)),
        # 2nd row: full-screen cameras, music ----------
        (0x004080, "Face", chord(Keycode.KEYPAD_FOUR)),
        (0x004080, "Top", chord(Keycode.KEYPAD_FIVE)),
        (0x008080, "Music", chord(Keycode.KEYPAD_SIX)),
        # 3rd row: security picture, mute, break ----------
        (0xFF0000, "Secret", chord(Keycode.KEYPAD_ONE)),
        (0x008080, "Mic", chord(Keycode.KEYPAD_TWO)),
        (0xFF8C00, "BRB", chord(Keycode.KEYPAD_THREE)),
        # 4th row: show/hide small cameras, end ----------
        (0x101010, "+Face", chord(Keycode.PAGE_UP)),
        (0x101010, "+Top", chord(Keycode.PAGE_DOWN)),
        (0x778899, "End", chord(Keycode.KEYPAD_ZERO)),
    ],
}
