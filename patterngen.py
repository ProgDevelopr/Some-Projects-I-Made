"""05.12.2026"""

from random import choice
from string import hexdigits

from rich.console import Console

BLOCK = "██"
c = Console()
while True:
    try:
        c.print(
            f"[bold {'#' + ''.join(choice(hexdigits) for _ in range(6)).upper()}]{BLOCK}[/]",
            end="",
        )
    except KeyboardInterrupt:
        break
