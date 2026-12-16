"""12.12.2026"""

from shutil import rmtree
from os.path import isdir, splitext
from os import listdir, remove

if isdir("__pycache__"):
    rmtree("__pycache__")

ILLEGAL_EXTENSIONS = (".exe", ".pyc")  # Removes any file containing binary information.
for item in listdir():
    if splitext(item)[-1] in ILLEGAL_EXTENSIONS:
        try:
            remove(item)
        except OSError as err:
            print(f"Couldn't remove {item}: {err}")
