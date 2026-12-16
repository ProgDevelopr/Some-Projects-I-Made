"""20.11.2026"""

from argparse import ArgumentParser

import customtkinter as ctk

root = ctk.CTk()
root.geometry("290x90")
root.title("Tally")
root.minsize(290, 90)
root.maxsize(290, 90)
root.configure(fg_color="#2C2D2E")

p = ArgumentParser("Tally program.")
p.add_argument("-s", "--sayi", type=int)
sayi = p.parse_args().sayi


def increment():
    """Increments the tally."""
    v = int(counter_label.cget("text"))
    counter_label.configure(text=str(v + 1))


def decrement():
    """Decrements the tally."""
    v = int(counter_label.cget("text"))
    if v != 0:
        counter_label.configure(text=str(v - 1))


FONT = "JetBrainsMono NF"
app_font = (FONT, 30)
s_app_font = (FONT, 20)

counter_label = ctk.CTkLabel(
    root, text=str(abs(int(sayi))) if sayi else "0", font=app_font, text_color="#FFFFFF"
)
counter_label.pack(pady=10)

button_frame = ctk.CTkFrame(root)
button_frame.pack(fill="x", side="bottom")

add = ctk.CTkButton(
    button_frame,
    text="+",
    corner_radius=0,
    command=increment,
    font=s_app_font,
    fg_color="#3eb030",
    hover_color="#359628",
    text_color="#FFFFFF",
)
add.pack(side="left", fill="x", expand=True)

sub = ctk.CTkButton(
    button_frame,
    text="-",
    corner_radius=0,
    command=decrement,
    font=s_app_font,
    fg_color="#b03830",
    hover_color="#96312a",
    text_color="#FFFFFF",
)
sub.pack(side="left", fill="x", expand=True)

root.mainloop()
