"""Display the seven-day forecast in a table."""

import tkinter as tk
from datetime import datetime
from tkinter import ttk

from ui_colours import BACKGROUND_COLOUR, TEXT_COLOUR


def show_forecast(frame, daily, format_temperature):
    for widget in frame.winfo_children():
        widget.destroy()

    tk.Label(
        frame, text="7-Day Forecast", font=("Arial", 13, "bold"),
        bg=BACKGROUND_COLOUR, fg=TEXT_COLOUR
    ).pack(anchor="w", pady=(0, 8))

    columns = ("date", "low", "high", "precipitation")
    style = ttk.Style(frame)
    style.configure("Forecast.Treeview", background="white", fieldbackground="white", foreground="black")
    style.configure("Forecast.Treeview.Heading", background="white", foreground="black")
    style.map("Forecast.Treeview", background=[("selected", "royalblue")], foreground=[("selected", "white")])
    table = ttk.Treeview(
        frame, columns=columns, show="headings",
        height=len(daily["time"]), style="Forecast.Treeview"
    )
    for column, heading, width in (
        ("date", "Date", 150),
        ("low", "Low", 90),
        ("high", "High", 90),
        ("precipitation", "Precipitation (mm)", 140),
    ):
        table.heading(column, text=heading)
        table.column(column, width=width, minwidth=60, anchor="center")

    for index, date in enumerate(daily["time"]):
        day = datetime.strptime(date, "%Y-%m-%d").strftime("%a, %d %b")
        table.insert("", "end", values=(
            day,
            format_temperature(daily["temperature_2m_min"][index]),
            format_temperature(daily["temperature_2m_max"][index]),
            daily["precipitation_sum"][index],
        ))
    table.pack(fill="x")
