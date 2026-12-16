"""12.12.2026"""

from time import sleep
from typing import NoReturn
from os import name, system
from os.path import isfile
from sys import exit as e
from json import load, dump
from json.decoder import JSONDecodeError as jsonde

from keyboard import read_key


class JSONFile:
    """A class to manage JSON files."""

    def __init__(self, filenm):
        self.filenm = filenm
        if not isfile(filenm):
            self.write({})

    def error(self, msg="Something went wrong.") -> NoReturn:
        """
        Print error messages.

        Args:
            msg: The error message.
        """
        print(f"Error: {msg}")
        e(1)

    def write(self, d) -> bool:
        """
        Writes to set JSON

        Args:
            d: The dictionary to write.
        """
        try:
            with open(self.filenm, "w", encoding="utf-8") as f:
                dump(d, f, indent=4)
        except OSError:
            print(f'Something went wrong when writing to "{self.filenm}".')
            return False
        return True

    def read(self) -> dict[str, bool]:
        """Reads the set JSON file"""
        content = {}
        try:
            with open(self.filenm, "r", encoding="utf-8") as f:
                content = load(f)
        except jsonde:
            self.error("Cannot read the required JSON. Does it start and end properly?")
        except UnicodeError:
            self.error(f'Please check for any special characters in "{self.filenm}".')
        except PermissionError:
            self.error(f"Access to {self.filenm} blocked by OS.")
        except FileNotFoundError:
            self.error(f'File "{self.filenm}" not found.')
        except OSError:
            self.error()

        if not isinstance(content, dict):
            self.error("JSON must have key-value pairs.")

        if not all(isinstance(x, bool) for x in content.values()):
            self.error('JSON doesn\'t meet the required "{ str: bool }" format.')

        return content


def clear():
    """Clears the screen"""
    system("cls" if name == "nt" else "clear")


def list_tasks(d, idx):
    """
    Lists the tasks in the JSON file.

    Args:
        d: The dictionary. (read JSON file)
    """
    print(f"Tasks for today ({len(d)}):")
    for i, (k, v) in enumerate(d.items()):
        print(f"{'>' if i == idx else ' '} [{'*' if v else ' '}] {k}")


def main():  # pylint: disable=too-many-branches
    """The main function."""
    json_file = JSONFile("todo.json")
    todo_list = json_file.read()

    cursor_idx = 0
    current_task = ""
    try:
        while True:
            clear()
            if not todo_list:
                print('You don\'t have any tasks! press "+" to add one.\n')
            else:
                list_tasks(todo_list, cursor_idx)
                current_task = list(todo_list.keys())[cursor_idx]

            key = read_key(suppress=True)
            sleep(0.092)

            if key in ("esc", "q"):
                break

            if key == "enter":
                if not todo_list:
                    print("You have no tasks to complete or finish.")
                    sleep(1)
                    continue
                todo_list[current_task] = not todo_list[current_task]

            elif key == "+":
                new_task = input("\nTask: ").strip()
                if new_task:
                    todo_list[new_task] = False
                read_key(suppress=True)

            elif key == "-":
                if not todo_list:
                    print("You have no tasks to delete.")
                    sleep(1)
                    continue

                if cursor_idx == len(todo_list) - 1 and cursor_idx != 0:
                    cursor_idx -= 1

                todo_list.pop(current_task)

            elif key == "up" and cursor_idx > 0:
                cursor_idx -= 1

            elif key == "down" and cursor_idx < len(todo_list) - 1:
                cursor_idx += 1

    finally:
        status = json_file.write(todo_list)
        clear()
        q = "'"
        msg = "Saved" if status else f"Couldn{q}t save"
        print(f'{msg} to "{json_file.filenm}".')


if __name__ == "__main__":
    main()
