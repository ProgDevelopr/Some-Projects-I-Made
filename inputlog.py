"""01.12.2026"""

from argparse import ArgumentParser
from os.path import isfile
from os import name

from subprocess import run


def write(filenm, write_content=""):
    """
    Writes to the given file.

    Args:
        filenm: The file to write.
        write_content: What to write. (set to \"\" by default.)
    """
    with open(filenm, "w", encoding="utf-8") as f:
        f.write(write_content)


def append_file(filenm, content):
    """
    Appends to the given file.

    Args:
        filenm: The file to append.
        content: What to append.
    """
    with open(filenm, "r", encoding="utf-8") as f:
        read = f.read().strip()
    with open(filenm, "a", encoding="utf-8") as f:
        f.write(("\n" if read else "") + content)


p = ArgumentParser()
p.add_argument("--file", "-f", default="inputlog.txt", type=str)
file = p.parse_args().file

if not isfile(file):
    write(file)

user_input = " "

processes = {
    "!clear_file": lambda: write(file),
    "!clear": lambda: run("clear" if name != "nt" else "cls", shell=True, check=True),
    "": lambda: p.exit(0),
}

while True:
    try:
        user_input = input(": ")
        formatted_inp = user_input.lower().strip()
        if formatted_inp in processes:
            processes[formatted_inp]()
        else:
            append_file(file, user_input)
    except KeyboardInterrupt:
        break
    except FileNotFoundError:
        print("File doesn't exist.")
        break
