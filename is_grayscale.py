"""25.11.2026"""

from argparse import ArgumentParser
from string import hexdigits


def format_hex_len(*args) -> int:
    """
    Returns the count of distinct channels in given RGB value.

    Args:
        *args: The channels. (Red, green and blue)
    """
    if len(args) <= 3:
        return len(tuple(set(x.lower() for x in args)))
    return 3


p = ArgumentParser()
p.add_argument("hex_code")
hex_code = p.parse_args().hex_code.removeprefix("#")

if not all(x in hexdigits for x in hex_code):
    p.error(f"Invalid hex code. Hexadecimal chars include:\n{hexdigits}")

if len(hex_code) != 6:
    print(f"The lenght of a hex code must be six. (Entered: {len(hex_code)})")

if format_hex_len(hex_code[:2], hex_code[2:4], hex_code[4:6]) == 1:
    print("It is a grayscale colour.")
else:
    print("It is not a grayscale colour.")
