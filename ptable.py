"""14.12.2026"""

import sqlite3
from argparse import ArgumentParser
from os.path import isfile


def build_parser():
    """Builds the parser provided by `argparse`."""
    p = ArgumentParser("")
    p.add_argument("file", type=str)
    p.add_argument("tables", type=str, nargs="+")
    return p


def find_longest(l):
    """
    Finds the longest element in an array.

    Args:
        l: The iterable to use for this process.
    """
    if l:
        lenghts = map(len, [str(x) for x in l])
        return max(lenghts)
    return 1


def categorize_columns(table_content):
    """
    It grabs rows and makes them horizontal. (columns)

    Args:
        table_content: The table's content.
    """
    row_len = len(table_content[0])
    columns = {x: [] for x in range(row_len)}
    for r in table_content:
        for index, element in enumerate(r):
            columns[index].append(element)
    return columns


parser = build_parser()
args = parser.parse_args()

if not isfile(args.file):
    parser.error(f'Given ".db" file, "{args.file}" doesn\'t exist.')

conn = sqlite3.connect(args.file)
cursor = conn.cursor()

if not args.tables:
    parser.error("No table was provided.")

for table in args.tables:

    cursor.execute(f"SELECT * FROM {table}")
    rows = cursor.fetchall()

    cols = categorize_columns(rows)
    longs = []
    for col in cols.values():
        longs.append(find_longest(col))

    title = f"{args.file} - {table}"
    print(title)
    print(f'+{"+".join(["-" * (i + 2) for idx, i in enumerate(longs)])}+')
    for row in rows:
        row_end = len(row) - 1
        print("|", end="")
        for idx, item in enumerate(row):
            print(
                f" {item:<{longs[idx]}}{' |' if idx!=row_end else ''}{' |' if idx==row_end else ''}",
                end="",
            )
        print()
    print(f'+{"+".join(["-" * (i + 2) for idx, i in enumerate(longs)])}+')

conn.close()
