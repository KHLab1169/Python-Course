import tkinter as tk


def convert(text):
    """Turn Celsius text into a Fahrenheit message."""
    try:
        celsius = float(text)
    except ValueError:
        return "Please type a number"
    fahrenheit = celsius * 9 / 5 + 32
    return f"{celsius:g} °C = {fahrenheit:.1f} °F"


def build_window():
    window = tk.Tk()
    window.title("Celsius to Fahrenheit")

    entry = tk.Entry(window, width=10)
    entry.grid(row=0, column=0, padx=5, pady=5)
    tk.Label(window, text="°C").grid(row=0, column=1)

    result = tk.Label(window, text="")
    result.grid(row=1, column=0, columnspan=3, pady=5)

    def on_click():
        result.config(text=convert(entry.get()))

    tk.Button(window, text="Convert", command=on_click).grid(row=0, column=2, padx=5)
    return window


if __name__ == "__main__":
    # The logic can be checked without a window
    assert convert("100") == "100 °C = 212.0 °F"
    assert convert("abc") == "Please type a number"
    build_window().mainloop()