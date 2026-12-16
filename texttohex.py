"""27.11.2026"""

from argparse import ArgumentParser

p = ArgumentParser()
p.add_argument("sentences", type=str, nargs="+")
sentences = p.parse_args().sentences

newline = "\n"
for idx, sentence in enumerate(sentences):
    if len(sentences) > 1:
        print(f'"{sentence}":')
        newline = "\n\n" if idx != len(sentences) - 1 else "\n"
    print(
        " ".join(hex(ord(c)).upper().strip().removeprefix("0X") for c in sentence),
        end=newline,
    )
