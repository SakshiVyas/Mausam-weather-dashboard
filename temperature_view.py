"""Show the temperature unit buttons"""

import tkinter as tk
from ui_colours import BACKGROUND_COLOUR, PRIMARY_COLOUR, TEXT_COLOUR


class TemperatureView:
    def __init__(self, dashboard):
        unit_options = tk.Frame(dashboard.window, bg=BACKGROUND_COLOUR, padx=2, pady=2)
        unit_options.place(relx=1, x=-40, y=20, anchor="ne")

        def use_celsius():
            dashboard.set_temperature_unit("C")

        def use_fahrenheit():
            dashboard.set_temperature_unit("F")

        self.buttons = {}
        for unit, command in (("C", use_celsius), ("F", use_fahrenheit)):
            button = dashboard.make_button(unit_options, f"°{unit}", command, BACKGROUND_COLOUR)
            button.pack(side="left")
            self.buttons[unit] = button
        self.update_buttons(dashboard.temperature_unit)

    def update_buttons(self, unit):
        for option, button in self.buttons.items():
            if option == unit:
                button.config(bg=PRIMARY_COLOUR, fg=BACKGROUND_COLOUR, relief="sunken")
            else:
                button.config(bg=BACKGROUND_COLOUR, fg=TEXT_COLOUR, relief="flat")
