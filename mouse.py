"""22.11.2026"""

from time import sleep

from pyautogui import position, moveTo, size
from keyboard import is_pressed as p

move_x, move_y = size()[0] // 2, size()[-1] // 2
while True:
    try:
        if p("win") and p("shift"):
            move_x, move_y = position()
            print(f"X: {move_x}, Y: {move_y}")
            sleep(0.23)
        if p("win") and p("alt"):
            print("Moved cursor.")
            moveTo(move_x, move_y)
            sleep(0.23)
    except KeyboardInterrupt:
        break
