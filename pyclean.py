"""12.12.2026"""

from os import listdir, remove
from os.path import isdir, splitext
from shutil import rmtree

if isdir("__pycache__"):
    rmtree("__pycache__")

ILLEGAL_EXTENSIONS = (".exe", ".pyc")  # Removes any file containing binary information.
for item in listdir():
    if splitext(item)[-1] in ILLEGAL_EXTENSIONS:
        try:
            print(f"Found {item}...")
            remove(item)
        except OSError as err:
            print(f"Couldn't remove {item}: {err}")
