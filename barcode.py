"""The barcode name generator."""

from argparse import ArgumentParser
from random import choice

parser = ArgumentParser("")
parser.add_argument("-l", "--length", default=10, type=int)
length = parser.parse_args().length

PIPES: str = "lIlIIl"
print("".join(choice(PIPES) for _ in range(length)))
