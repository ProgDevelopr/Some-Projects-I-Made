"""11.12.2026"""

from argparse import ArgumentParser
from os.path import isfile
from json import dump

from yaml import safe_load

parser = ArgumentParser()
parser.add_argument("files", nargs="+")
files = parser.parse_args().files

for file in files:
    if not isfile(file):
        parser.error(f'"{file}" can\'t be read.')

    with open(file, "r", encoding="utf-8") as f:
        yaml_content: dict = safe_load(f)

    new_json = f"{file.split('.')[0]}.json"
    with open(new_json, "w", encoding="utf-8") as f:
        dump(yaml_content, f, indent=2)
