"""19.11.2026"""

from time import sleep
from argparse import ArgumentParser
from random import randint

p = ArgumentParser()
p.add_argument("sentence", nargs="+")
p.add_argument("--amount", "-a", type=int, default=7)
p.add_argument("--sleep", "-s", type=float, default=0.07)
args = p.parse_args()
sentences = args.sentence

try:
    for sentence in sentences:
        new_str = ""
        for idx, char in enumerate(sentence):
            new_str += char
            if idx != len(sentence) - 1:
                for i in range(args.amount):
                    ph_str = new_str + str(randint(1, 9))
                    print(f"\r{ph_str}", end="")
                    sleep(args.sleep)
            else:
                print(f"\r{sentence}")
except KeyboardInterrupt:
    p.error("Program interrupted by user.")
