"""22.11.2026"""

from argparse import ArgumentParser
from os.path import isfile, abspath
from time import perf_counter as pc

LEVEL = 7


def build_parser():
    """Builds the arguments list."""
    p = ArgumentParser()
    p.add_argument("-to", default="code", choices=("code", "c", "human", "h"))
    group = p.add_mutually_exclusive_group(required=True)
    group.add_argument("--file", "-f", type=str)
    group.add_argument("--sentence", "-s", type=str)
    return p


def encoder(letter):
    """
    Encodes the given letter.

    Args:
        letter: The letter.
    """
    my_letter = ord(letter)
    return f"{':'*(my_letter // LEVEL)}{'.'*(my_letter % LEVEL)}"


def decoder(letter):
    """
    Decodes the given letter.

    Args:
        letter: The letter.
    """
    return chr((letter.count(":") * LEVEL) + (letter.count(".")))


def process(text, to):
    """
    The process of encoding or decoding.

    Args:
        text: The text used in transformation.
        to: What to convert to.
    """
    if to in ("code", "c"):
        return " ".join([encoder(x) for x in text.lstrip()])
    if not all(x in ":. \n\t" for x in text.strip()):
        raise ValueError()
    return "".join([decoder(x) for x in text.split()])


def write_file(filenm, to):
    """
    Write to given file.

    Args:
        filenm: File name to save to.
        to: What to convert to.
    """
    with open(filenm, "r", encoding="utf-8") as f:
        source = f.read()
    result = process(source, to)
    with open(filenm, "w", encoding="utf-8") as f:
        f.write(result)


def main():
    """Main function."""
    p = build_parser()
    args = p.parse_args()

    start = pc()
    try:
        if args.file is not None:
            if not isfile(args.file):
                p.error(f"Unable to read file: {args.file}")
            write_file(args.file, args.to)
            print(f"Wrote results to {abspath(args.file)} in {pc()-start:.3f} seconds.")

        elif args.sentence.strip():
            var = process(args.sentence, args.to)
            print(var)
            print(f"Printed the result in {pc()-start:.3f} seconds.")
    except ValueError:
        p.error('The code must contain ":", " " and ".".')
    except KeyboardInterrupt:
        p.error("Quitted on user request.")


if __name__ == "__main__":
    main()
