"""01.12.2026"""

from argparse import ArgumentParser
from random import randint
from time import sleep

from pyautogui import FailSafeException, moveTo, size

p = ArgumentParser()
p.add_argument("--wait", "-w", type=float, default=0.75)
seconds = p.parse_args().wait

x, y = size()
FAILSAFE = True

while True:
    try:
        moveTo(randint(0, x), randint(0, y))
        sleep(seconds)
    except (KeyboardInterrupt, FailSafeException):
        break
