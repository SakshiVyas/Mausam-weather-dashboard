"""Show a chart of temperature and rain"""

from datetime import datetime

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from ui_colours import CARD_COLOUR, TEXT_COLOUR, SECONDARY_TEXT_COLOUR


class ChartManager:
    def __init__(self, parent):
        self.figure = Figure(figsize=(6.2, 2.5), dpi=100)
        self.chart = self.figure.add_subplot(111)
        self.precipitation_chart = self.chart.twinx()

        self.chart_canvas = FigureCanvasTkAgg(
            self.figure,
            master=parent
        )

        self.chart_canvas.get_tk_widget().pack(pady=10)

    def update_chart(self, daily, unit="C"):
        dates = daily["time"]
        temperatures = daily["temperature_2m_mean"]
        precipitation = daily["precipitation_sum"]
        days = []
        for date in dates:
            day = datetime.strptime(date, "%Y-%m-%d")
            days.append(day.strftime("%a"))

        positions = range(len(days))

        self.chart.clear()
        self.precipitation_chart.clear()
        self.figure.set_facecolor(CARD_COLOUR)
        self.precipitation_chart.set_facecolor(CARD_COLOUR)
        self.chart.set_zorder(2)
        self.chart.patch.set_visible(False)

        bars = self.precipitation_chart.bar(
            positions, precipitation, width=0.25, color="lightblue", alpha=0.7, label="Precipitation"
        )
        # Keep bars in the lower third and avoid a zero-height axis in dry weeks.
        peak = max(precipitation, default=0)
        if peak > 0:
            self.precipitation_chart.set_ylim(0, peak * 3)
        else:
            self.precipitation_chart.set_ylim(0, 1)

        lines = self.chart.plot(
            positions, temperatures, marker="o", color="salmon",
            linewidth=2, label="Average temperature"
        )
        line = lines[0]

        self.chart.set_title("7-Day Temperature and Precipitation", color=TEXT_COLOUR,
                             fontweight="bold", pad=30)
        self.chart.set_ylabel(f"Temperature (°{unit})", color=SECONDARY_TEXT_COLOUR)
        self.precipitation_chart.set_ylabel("Precipitation (mm)", color=SECONDARY_TEXT_COLOUR)
        self.precipitation_chart.yaxis.set_label_position("right")
        self.chart.legend(handles=[line, bars], frameon=False, ncol=2,
                          loc="lower center", bbox_to_anchor=(0.5, 1.01),
                          labelcolor=TEXT_COLOUR)
        self.chart.set_xticks(positions, days)
        self.chart.tick_params(axis="both", colors=SECONDARY_TEXT_COLOUR, labelsize=8)
        self.precipitation_chart.tick_params(axis="y", colors=SECONDARY_TEXT_COLOUR, labelsize=8)
        self.figure.tight_layout()
        self.chart_canvas.draw()
