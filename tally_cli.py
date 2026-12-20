"""20.11.2026"""

from os import name, system
from time import sleep


def draw(num):
    """
    Draws the menu.

    Args:
        num: The number to use.
    """
    system("cls" if name == "nt" else "clear")
    print(f"Tally; {num}\n")
    print('"+" to increment,\n"-" to decrement,\nEnter a number to change the value.')
    return input(": ").lower().strip()


n = 0
while True:
    try:
        option = draw(n)
        if option == "+":
            n += 1
        elif option == "-":
            if n != 0:
                n -= 1

        if option.isdigit() or str(abs(int(option))).isdigit():
            n = abs(int(option))
        else:
            print('Please enter "+", "-" or a number.')
            sleep(1)

    except KeyboardInterrupt:
        print("0")
        break
    except ValueError:
        continue
