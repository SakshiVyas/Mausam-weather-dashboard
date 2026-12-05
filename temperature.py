"""Change and show temperatures"""


def convert_temperature(temperature, unit):
    """Convert from Celsius without rounding the result."""
    if unit == "F":
        return temperature * 9 / 5 + 32
    return temperature


def format_temperature(temperature, unit):
    return f"{convert_temperature(temperature, unit):.1f} °{unit}"
