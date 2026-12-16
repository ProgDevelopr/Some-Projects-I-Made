"""19.11.2026"""

from argparse import ArgumentParser

operation_table = {
    "&": lambda n, m: n & m,
    "|": lambda n, m: n | m,
    "^": lambda n, m: n ^ m,
    ">>": lambda n, m: n >> m,
    "<<": lambda n, m: n << m,
}

p = ArgumentParser("")
p.add_argument("op", choices=("~", "&", "|", "^", "<<", ">>"), type=str)
p.add_argument("nums", nargs="+")
args = p.parse_args()

try:
    nums = [int(x) for x in args.nums]
except ValueError:
    p.error("Please enter proper numbers.")

op = args.op

match op:
    case "&" | "|" | "^" | ">>" | "<<":
        if len(nums) % 2 != 0:
            p.error(f'The mode "{op}" requires pair(s) of arguments to work.')
        for i in range(0, len(nums), 2):
            n = nums[i]
            n2 = nums[i + 1]
            print(f"{n} {op} {n2} = {operation_table[op](n, n2)}")
    case "~":
        for n in nums:
            print(f"~{n} = {~n}")
