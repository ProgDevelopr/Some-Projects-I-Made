"""05.12.2026"""

from datetime import datetime
from time import sleep

import customtkinter as ctk


def destroy():
    """Quits the window."""
    root.quit()
    root.destroy()


i = 0
while True:
    try:
        hour = datetime.now().hour
        print(hour)
        if hour >= 9 + 12:
            i += 1
            root = ctk.CTk()
            ok_button = ctk.CTkButton(
                root,
                font=("JetBrainsMono NF SemiBold", 16),
                text="It is currently above 9, and I must do my work.",
                corner_radius=0,
                command=destroy,
            )
            ok_button.pack(fill="both", expand=True)
            root.mainloop()
            if i >= 5:
                break
            sleep(5)
        else:
            sleep(60)
    except KeyboardInterrupt:
        break
    except Exception as e:  # pylint: disable=broad-exception-caught
        root = ctk.CTk()
        ctk.CTkLabel(root, text=str(e)).pack()
        root.mainloop()
