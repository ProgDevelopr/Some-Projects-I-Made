"""29.11.2026"""

from os.path import isfile
from tkinter import messagebox as msg

import customtkinter as ctk

root = ctk.CTk()
root.geometry("700x450")
root.title("Notepad")
root.minsize(285, 75)

current_file = ""  # pylint: disable=invalid-name


def open_file():
    """Opens a file."""
    global current_file  # pylint: disable=global-statement
    temp = current_file
    current_file = ctk.filedialog.askopenfilename()
    if not current_file.strip():
        current_file = temp
        return

    if not isfile(current_file):
        msg.showerror("Error", "Unable to read input file.")
        return

    with open(current_file, "r", encoding="utf-8") as f:
        text_editor.delete("0.0", "end")
        text_editor.insert("0.0", f.read())


def save_file():
    """Saves a file."""
    filenm = current_file if current_file else ctk.filedialog.asksaveasfilename()
    if not filenm.strip():
        return
    with open(filenm, "w", encoding="utf-8") as f:
        f.write(text_editor.get("0.0", "end"))


button_font = ("JetBrainsMono NF SemiBold", 14)
text_font = ("JetBrainsMono NF Medium", 16)

options_frame = ctk.CTkFrame(
    root,
    height=35,
    corner_radius=0,
)
options_frame.pack(side="top", fill="x", pady=0, padx=0)

open_button = ctk.CTkButton(
    options_frame,
    corner_radius=9,
    text="Open...",
    font=button_font,
    command=open_file,
    text_color="#FFFFFF",
)
open_button.pack(side="left", expand=True, fill="x", padx=(5, 2.5))

save_button = ctk.CTkButton(
    options_frame,
    corner_radius=9,
    text="Save",
    font=button_font,
    command=save_file,
    text_color="#FFFFFF",
)
save_button.pack(side="left", expand=True, fill="x", padx=(2.5, 5))

text_editor = ctk.CTkTextbox(root, font=text_font, text_color="#FFFFFF")
text_editor.pack(fill="both", expand=True, side="bottom", pady=5, padx=5)

root.mainloop()
