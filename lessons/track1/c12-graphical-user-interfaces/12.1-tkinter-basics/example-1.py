import tkinter as tk

def tip_text(bill_text, percent):
    """Pure logic, testable without a window."""
    try:
        bill = float(bill_text)
    except ValueError:
        return "Type the bill amount, like 42.50"
    tip = bill * percent / 100
    return f"Tip {tip:.2f}, total {bill + tip:.2f}"

def on_calculate():
    result.config(text=tip_text(bill_entry.get(), 15))

window = tk.Tk()
window.title("Tip calculator")

tk.Label(window, text="Bill:").grid(row=0, column=0, padx=8, pady=8)
bill_entry = tk.Entry(window, width=10)
bill_entry.grid(row=0, column=1, padx=8)
tk.Button(window, text="Calculate 15%", command=on_calculate).grid(row=1, column=0, columnspan=2)
result = tk.Label(window, text="")
result.grid(row=2, column=0, columnspan=2, pady=8)

window.mainloop()