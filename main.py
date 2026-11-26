"""Start the Mausam desktop application."""

from window_view import create_window, create_heading


def main():
    window = create_window()
    create_heading(window)
    window.mainloop()


if __name__ == "__main__":
    main()
