import tkinter as tk


def convert(text):
    try:
        celsius = float(text)
    except ValueError:
        return "Please type a number"
    fahrenheit = celsius * 5 / 9 + 32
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
    build_window().mainloop()
