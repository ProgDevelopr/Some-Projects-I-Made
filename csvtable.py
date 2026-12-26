"""A program to turn CSV files into TXT tables."""

from argparse import ArgumentParser
from csv import DictReader
from os.path import splitext


def separator_line(widths: list[int]) -> str:
    """
    Draws a separator line between rows for the table.

    Args:
        widths: An array that tells us how long the columns will be.

    Returns:
        The formatted separator line, without a trailing newline.
    """
    return f"|{'|'.join('-'*(n+2) for n in widths)}|\n"


def read_csv(file_name: str) -> list[dict[str, str]]:
    """
    Reads the given .csv file.

    Args:
        file_name: The .csv file.

    Returns:
        Then content of the CSV as a dictionary.

    Raises:
        FileNotFoundError: If the given file doesn't exist.
    """
    print(f'Found "{file_name}"...')
    with open(file_name, "r", encoding="utf-8", newline="") as f:
        csv_content = list(DictReader(f, restval=""))
    return csv_content


def format_row(items: list[str], widths: list[int]) -> str:
    """
    Formats a row.

    Args:
        items: The row's contents.
        width: The width to align with.

    Returns:
        The formatted row.

    """
    return (
        f'| {" | ".join(item.ljust(width) for item, width in zip(items, widths))} |\n'
    )


def main() -> None:
    """The main function to test/run code."""

    parser = ArgumentParser()
    parser.add_argument("files", nargs="+")
    files = parser.parse_args().files

    for file in files:
        content = read_csv(file)
        if not content:
            print(f'"{file}" is empty.\n')
            continue

        max_lengths = {k: len(k) for k in content[0]}
        for row in content:
            for k, v in row.items():
                max_lengths[k] = max(len(v), 0 if k is None else max_lengths[k])

        text_file: str = f"{splitext(file)[0]}.txt"
        separator: str = separator_line(list(max_lengths.values()))

        print(f'Writing to "{text_file}"...')
        with open(text_file, "w", encoding="utf-8") as f:
            f.write(separator)
            f.write(
                f"{format_row(list(content[0].keys()), list(max_lengths.values()))}{separator}"
            )
            for row in content:
                f.write(
                    f"{format_row(list(row.values()), list(max_lengths.values()))}{separator}"
                )

        print(f"Written {len(content)} row(s).\n")


if __name__ == "__main__":
    main()
