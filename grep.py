"""27.11.2026"""

from argparse import ArgumentParser
from os.path import isfile

from rich.console import Console

lower_tr = {
    "I": "ı",
    "İ": "i",
}


def lower(txt):
    """
    Makes the given text lowercase.

    Args:
        txt: The text to do this action upon.
    """
    if not args.english:
        return "".join(x if x not in lower_tr else lower_tr[x] for x in txt).lower()
    return txt.lower()


p = ArgumentParser()
p.add_argument("file", type=str)
p.add_argument("pattern", type=str)
p.add_argument("--english", "-en", action="store_true")
args = p.parse_args()

c = Console(color_system="truecolor")
if not args.pattern.strip():
    c.print("Please enter [blue]a pattern[/].")
    p.exit(1)

if not isfile(args.file):
    c.print(f'[salmon1]Cannot read given file:[/] "{args.file}"[salmon1].[/]')
    c.print(
        "Try [blue]making the file[/] if it doesn't exist or [blue]type it correctly[/]."
    )
    p.exit(1)

with open(args.file, "r", encoding="utf-8") as f:
    content = f.readlines()

low_pat = lower(args.pattern)
for i, line in enumerate(content):
    low_line = lower(line)

    if low_pat not in low_line:
        continue

    end_idx = 0
    indices = {}  # Beginning: End

    while True:
        start_idx = low_line.find(low_pat, end_idx)
        if start_idx == -1:
            break
        end_idx = start_idx + len(low_pat)
        indices[start_idx] = end_idx

    for k, v in indices.items():
        c.print(f"[#000000]({i})[/] {line[0:k]}[bold green3]{line[k:v]}[/]{line[v:]}")

COUNT = lower("".join(content)).count(low_pat)
if COUNT > 0:
    c.print(
        f'\nThe pattern "{args.pattern}" is repeated [bold salmon1]{COUNT}[/] times.'
    )
else:
    c.print(f'\nThe pattern "{args.pattern}" isn\'t repeated [bold salmon1]at all[/].')
