"""24.11.2026"""

from time import sleep

from keyboard import is_pressed as pressed

i = 0
while True:
    try:
        print(f"\r{i} ", end="")

        if pressed("enter"):
            i += 1
            sleep(0.125)

        elif pressed("backspace"):
            i -= 1
            sleep(0.125)

        elif pressed("shift+."):
            i //= 2
            sleep(0.125)

        elif pressed("."):
            i *= 2
            sleep(0.125)

        i = max(i, 0)

    except KeyboardInterrupt:
        break
