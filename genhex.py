"""01.12.2026"""

from random import choice
from string import hexdigits

print(f"#{''.join(choice(hexdigits) for x in range(6)).upper()}")
