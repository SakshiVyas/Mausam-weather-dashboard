"""Display the seven-day forecast cards."""

import tkinter as tk
from datetime import datetime

from ui_colours import BACKGROUND_COLOUR, CARD_COLOUR, SECONDARY_TEXT_COLOUR, TEXT_COLOUR


def show_forecast(frame, daily, format_temperature):
    for widget in frame.winfo_children():
        widget.destroy()

    tk.Label(
        frame, text="7-Day Forecast", font=("Arial", 13, "bold"),
        bg=BACKGROUND_COLOUR, fg=TEXT_COLOUR
    ).pack(anchor="w", pady=(0, 8))
    cards = tk.Frame(frame, bg=BACKGROUND_COLOUR)
    cards.pack(fill="x")

    for index, date in enumerate(daily["time"]):
        day = datetime.strptime(date, "%Y-%m-%d").strftime("%a\n%d %b")
        cards.columnconfigure(index, weight=1, uniform="day")
        card = tk.Frame(cards, bg=CARD_COLOUR, padx=2, pady=10)
        card.grid(row=0, column=index, sticky="nsew", padx=5)
        tk.Label(
            card, text=day, bg=CARD_COLOUR, fg=TEXT_COLOUR,
            font=("Arial", 10, "bold")
        ).pack(pady=(0, 8))
        high = format_temperature(daily["temperature_2m_max"][index])
        low = format_temperature(daily["temperature_2m_min"][index])
        tk.Label(
            card, text=f"{high}\n{low}", bg=CARD_COLOUR, fg=SECONDARY_TEXT_COLOUR
        ).pack()
