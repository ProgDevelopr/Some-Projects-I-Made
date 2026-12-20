"""04.12.2026"""

from time import sleep

from keyboard import is_pressed as press
from pyautogui import pixel, position


def to_hex(channel):
    """
    Turns the given RGB channel to hexadecimal.

    Args:
        channel: The given channel to convert. (Red, blue or green)
    """
    h = hex(channel)[2:]
    return (h if len(str(h)) != 1 else "0" + h).upper()


while True:
    try:
        if press("ctrl") and press("alt") and press("c"):
            x, y = position()
            pixel_rgb = pixel(x, y)
            print(
                f"#{''.join((to_hex(pixel_rgb[0]),to_hex(pixel_rgb[1]),to_hex(pixel_rgb[-1])))}"
            )
            sleep(0.2)
    except KeyboardInterrupt:
        break
