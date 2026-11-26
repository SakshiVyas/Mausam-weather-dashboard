"""Create the main window and its heading"""

import tkinter as tk
from ui_colours import BACKGROUND_COLOUR, TEXT_COLOUR, SECONDARY_TEXT_COLOUR


def create_window():
    window = tk.Tk()

    window.title("MAUSAM - Your Personal Weather Dashboard")

    window_width = 720
    window_height = window.winfo_screenheight() - 80
    window.geometry(f"{window_width}x{window_height}+0+30")

    window.configure(bg=BACKGROUND_COLOUR)

    return window


def create_heading(window):
    heading = tk.Label(
        window,
        text="MAUSAM",
        font=("Arial", 28, "bold"),
        bg=BACKGROUND_COLOUR,
        fg=TEXT_COLOUR
    )
    heading.pack(pady=(20, 5))

    subtitle = tk.Label(
        window,
        text="Your Personal Weather Dashboard",
        font=("Arial", 14),
        bg=BACKGROUND_COLOUR,
        fg=SECONDARY_TEXT_COLOUR
    )
    subtitle.pack()
