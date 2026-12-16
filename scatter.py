"""20.11.2026"""

from argparse import ArgumentParser
from random import shuffle

p = ArgumentParser()
p.add_argument("cumleler", nargs="+")
args = p.parse_args()

for cumle in args.cumleler:
    c = cumle.split(" ")
    shuffle(c)
    print(" ".join(c))
