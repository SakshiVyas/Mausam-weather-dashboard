"""Show favourite cities"""

import tkinter as tk

from search_view import location_label
from ui_colours import BACKGROUND_COLOUR, CARD_COLOUR, TEXT_COLOUR, SECONDARY_TEXT_COLOUR


def show_favourites(frame, favourites, select_city, remove_city):
    for widget in frame.winfo_children():
        widget.destroy()

    if not favourites:
        tk.Label(frame, text="No favourites yet.",
                 bg=BACKGROUND_COLOUR, fg=SECONDARY_TEXT_COLOUR).pack(anchor="w")
        return

    for index, city in enumerate(favourites):
        city_name = location_label(city)
        chip = tk.Frame(frame, bg=CARD_COLOUR, padx=8, pady=4,
                        highlightthickness=1, highlightbackground="lightgray")
        chip.grid(row=index // 3, column=index % 3, sticky="w", padx=3, pady=3)

        def select_favourite(event, favourite=city):
            select_city(favourite)

        def remove_selected(event, favourite=city):
            remove_city(favourite)

        city_label = tk.Label(chip, text=city_name, bg=CARD_COLOUR, wraplength=160,
                              fg=TEXT_COLOUR, font=("Arial", 11, "bold"))
        city_label.pack(side="left", padx=(0, 6))
        city_label.bind("<Button-1>", select_favourite)
        chip.bind("<Button-1>", select_favourite)

        remove_button = tk.Label(chip, text="×", font=("Arial", 12),
                                 fg=SECONDARY_TEXT_COLOUR, bg=CARD_COLOUR, takefocus=True)
        remove_button.pack(side="left")
        remove_button.bind("<Button-1>", remove_selected)
        remove_button.bind("<Return>", remove_selected)
        remove_button.bind("<space>", remove_selected)


class FavouritesView:
    def __init__(self, dashboard):
        self.dashboard = dashboard
        border = tk.Frame(dashboard.search_frame, bg="lightgray", padx=1, pady=1)
        border.pack(side="left", padx=1)
        button = dashboard.make_button(border, "☆", self.save_favourite, CARD_COLOUR)
        button.config(relief="flat", borderwidth=0, fg="black")
        button.pack(fill="both", expand=True)

        self.frame = tk.Frame(dashboard.window, bg=BACKGROUND_COLOUR)
        self.frame.pack(padx=40, pady=10, fill="x")
        self.update_favourites_display()

    def update_favourites_display(self):
        try:
            cities = self.dashboard.favourites_manager.load_favourites()
        except (OSError, ValueError):
            self.dashboard.search_view.show_message("Could not read favourites.")
            return
        show_favourites(self.frame, cities, self.dashboard.search_view.select_city, self.remove_favourite)

    def save_favourite(self):
        city = self.dashboard.selected_city
        show_message = self.dashboard.search_view.show_message
        if city is None:
            show_message("Please choose a location before saving.")
            return

        try:
            saved = self.dashboard.favourites_manager.save_favourite(city)
        except (OSError, ValueError):
            show_message("Could not save favourites. Check the favourites file.")
            return

        if saved:
            self.update_favourites_display()
            show_message(f"{city['name']} has been saved to favourites.")
        else:
            show_message(f"{city['name']} is already in favourites.")

    def remove_favourite(self, city):
        try:
            removed = self.dashboard.favourites_manager.remove_favourite(city)
        except (OSError, ValueError):
            removed = False

        if removed:
            self.update_favourites_display()
        else:
            self.dashboard.search_view.show_message(f"Could not remove {city['name']}.")
