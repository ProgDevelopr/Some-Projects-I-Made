"""19.11.2026"""

from argparse import ArgumentParser

p = ArgumentParser()
p.add_argument("bins", nargs="+")
binary_strs = p.parse_args().bins

for binary in binary_strs:
    if any(x not in "01" for x in binary):
        p.error("Binary only allows 1 and 0s.")

    decimal = 0
    for i, c in enumerate(binary[::-1]):
        if c == "1":
            decimal += 2**i
    print(f"{binary} = {decimal}")
