"""11.12.2026"""

from argparse import ArgumentParser
from time import sleep

parser = ArgumentParser()
parser.add_argument("start", type=int)
parser.add_argument("end", type=int)
parser.add_argument("cooldown", type=float)
args = parser.parse_args()

if args.start < args.end:
    parser.error("The end must be bigger or equal to the start.")

for n in range(args.start, 0, -1):
    print(f"\r{n} ", end="")
    if args.cooldown >= 0:
        sleep(args.cooldown)

    if n == args.end:
        print()
        break
