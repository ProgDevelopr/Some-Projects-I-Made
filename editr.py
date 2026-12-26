"""A basic file editor in Tkinter."""

import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.geometry("650x400")
root.title("Editr")

file_path: str = ""


def open_f() -> None:
    """Opens the given file."""
    global file_path
    file_path = filedialog.askopenfilename()
    if file_path.strip():
        with open(file_path, "r", encoding="utf-8") as f:
            textbox.delete("0.0", "end")
            textbox.insert("0.0", f.read())
        root.title(f"Editr - {file_path}")


def save_f() -> None:
    """Saves the current file."""
    if file_path.strip():
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(textbox.get(index1="0.0", index2="end"))


button_font = ("Consolas", 11)

options = tk.Frame(
    master=root,
)
options.pack(side="bottom", fill="x", pady=5, padx=5)

open_file = tk.Button(master=options, text="Open...", font=button_font, command=open_f)
open_file.pack(expand=True, side="left", fill="x")

save_file = tk.Button(master=options, text="Save...", font=button_font, command=save_f)
save_file.pack(expand=True, side="left", fill="x")

s = tk.Scrollbar(
    root,
)
s.pack(side="right", fill="y")

textbox = tk.Text(master=root, font=("Consolas", 14), yscrollcommand=s.set)
textbox.pack(padx=5, pady=5, fill="both", expand=True)

s.config(command=textbox.yview)

root.mainloop()
