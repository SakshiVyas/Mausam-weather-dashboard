"""Create the city search"""

import tkinter as tk

from ui_colours import BACKGROUND_COLOUR, CARD_COLOUR, PRIMARY_COLOUR, TEXT_COLOUR


def location_label(city):
    name = city["name"]
    country = city.get("country", "")
    if country:
        return f"{name}, {country}"
    return name


class SearchView:
    def __init__(self, dashboard):
        self.dashboard = dashboard
        self.city_results = []

    def create_search(self):
        dashboard = self.dashboard

        dashboard.search_frame = tk.Frame(
            dashboard.window,
            bg=BACKGROUND_COLOUR
        )
        dashboard.search_frame.pack(pady=(20, 2))

        self.message_label = tk.Label(
            dashboard.window, text="", bg=BACKGROUND_COLOUR,
            fg=TEXT_COLOUR, font=("Arial", 10)
        )
        self.message_label.pack(pady=(0, 10))

        self.search_field = tk.Frame(
            dashboard.search_frame, bg=CARD_COLOUR,
            highlightthickness=1, highlightbackground="lightgray",
            highlightcolor="lightgray"
        )
        self.search_field.pack(side="left", padx=(0, 10))

        self.city_entry = tk.Entry(
            self.search_field,
            font=("Arial", 14),
            width=28,
            relief="flat",
            bg=CARD_COLOUR,
            fg=TEXT_COLOUR,
            insertbackground=TEXT_COLOUR,
            highlightthickness=0,
            bd=0
        )
        self.city_entry.pack(side="left", ipady=5, padx=(10, 0))
        clear_button = tk.Label(
            self.search_field, text="×", bg=CARD_COLOUR, fg=TEXT_COLOUR,
            font=("TkDefaultFont", 16), takefocus=True
        )
        clear_button.pack(side="left", padx=(0, 5))
        clear_button.bind("<Button-1>", self.clear_search)
        clear_button.bind("<Return>", self.clear_search)
        clear_button.bind("<space>", self.clear_search)
        self.city_entry.bind(
            "<KeyRelease>",
            self.update_suggestions
        )

    def show_message(self, text):
        self.message_label.config(text=text)

    def create_suggestions(self):
        dashboard = self.dashboard
        dashboard.suggestion_list = tk.Listbox(
            dashboard.window,
            font=("Arial", 12),
            width=45,
            height=5,
            bg=CARD_COLOUR,
            fg=TEXT_COLOUR,
            selectbackground=PRIMARY_COLOUR,
            selectforeground=BACKGROUND_COLOUR,
            highlightthickness=1,
            highlightbackground="slategray",
            relief="flat",
            borderwidth=0
        )
        dashboard.suggestion_list.bind(
            "<<ListboxSelect>>",
            self.select_suggestion
        )

    def update_suggestions(self, event=None):
        city_name = self.city_entry.get().strip()
        self.show_message("")
        self.dashboard.selected_city = None

        if len(city_name) < 3:
            self.dashboard.suggestion_list.place_forget()
            self.city_results = []
            return

        dashboard = self.dashboard
        results = dashboard.weather_api.get_city_coordinates(city_name)
        if not results:
            self.city_results = []
            dashboard.suggestion_list.place_forget()
            if results is None:
                self.show_message("Could not search for cities. Please try again.")
            else:
                self.show_message("City not found. Please try another city.")
            return

        self.city_results = results
        dashboard.suggestion_list.delete(0, tk.END)
        for city in self.city_results:
            dashboard.suggestion_list.insert(tk.END, location_label(city))

        dashboard.suggestion_list.place(
            in_=self.search_field, x=0, rely=1, relwidth=1
        )

    def select_suggestion(self, event=None):
        selection = self.dashboard.suggestion_list.curselection()
        if selection and selection[0] < len(self.city_results):
            self.select_city(self.city_results[selection[0]])

    def select_city(self, city):
        dashboard = self.dashboard
        self.city_entry.delete(0, tk.END)
        self.city_entry.insert(0, location_label(city))
        dashboard.selected_city = city
        dashboard.suggestion_list.place_forget()
        dashboard.display_weather(city)

    def clear_search(self, event=None):
        self.city_entry.delete(0, tk.END)
        self.show_message("")
        self.dashboard.selected_city = None
        self.city_results = []
        self.dashboard.suggestion_list.place_forget()

        self.city_entry.focus()
