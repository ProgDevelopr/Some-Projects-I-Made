"""24.11.2026"""

from argparse import ArgumentParser
from string import digits, punctuation, ascii_letters
from random import choice

p = ArgumentParser()
p.add_argument("--len", "-l", type=int, default=10)
lenght = args = p.parse_args().len

CHARS = digits + punctuation + ascii_letters
print("".join(choice(CHARS) for _ in range(lenght)))
