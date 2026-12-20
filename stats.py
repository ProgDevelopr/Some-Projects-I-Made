"""24.11.2026"""

from argparse import ArgumentParser
from statistics import mean, multimode


def median(l):
    """
    Takes the median of a given array.

    Args:
        iter: The iterable to find the median with.
    """
    middle = len(l) // 2
    if len(l) % 2 != 0:
        return l[middle]
    return mean((l[middle - 1], l[middle]))


p = ArgumentParser("Muradi veri analizini kolaylaştirmak olan bir program.")
p.add_argument("option", choices=["ortalama", "ort", "medyan", "med", "mod", "m"])
p.add_argument("nums", nargs="+", type=int)
args = p.parse_args()

match args.option:
    case "ortalama" | "ort":
        print(f"Ortalama: {mean(args.nums)}.")
    case "medyan" | "med":
        print(f"Medyan: {median(args.nums)}.")
    case "mod" | "m":
        print(f"Mod(lar): {', '.join((str(x) for x in multimode(args.nums)))}.")
