import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.encoder import EncoderHandler
from kmk.extensions.media_keys import MediaKeys
from kmk.extensions.rgb import RGB

keyboard = KMKKeyboard()

keyboard.row_pins = (board.D0, board.D1, board.D2)
keyboard.col_pins = (board.D3, board.D4, board.D5)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

keyboard.extensions.append(MediaKeys())

encoder_handler = EncoderHandler()
encoder_handler.pins = ((board.D6, board.D7, board.D8, False),)
encoder_handler.map = [((KC.VOLD, KC.VOLU, KC.MUTE),)]
keyboard.modules.append(encoder_handler)

rgb = RGB(
    pixel_pin=board.D9,
    num_pixels=30,
    val_limit=90,
    val_default=90,
    hue_default=128,
    sat_default=255,
)
keyboard.extensions.append(rgb)

keyboard.keymap = [
    [
        KC.LCTRL(KC.LALT(KC.J)), KC.LCTRL(KC.LALT(KC.M)), KC.LCTRL(KC.LALT(KC.K)),
        KC.LCTRL(KC.LALT(KC.H)), KC.LCTRL(KC.LALT(KC.W)), KC.RGB_TOG,
        KC.LGUI(KC.LSFT(KC.S)),  KC.MPLY,                 KC.LGUI(KC.R),
    ]
]

if __name__ == "__main__":
    keyboard.go()