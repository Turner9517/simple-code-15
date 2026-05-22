import tkinter as tk

def celsius_to_fahrenheit():
    celsius = float(entry_celsius.get())
    fahrenheit = (celsius * 9/5) + 32
    entry_fahrenheit.delete(0, tk.END)
    entry_fahrenheit.insert(0, str(fahrenheit))

def fahrenheit_to_celsius():
    fahrenheit = float(entry_fahrenheit.get())
    celsius = (fahrenheit - 32) * 5/9
    entry_celsius.delete(0, tk.END)
    entry_celsius.insert(0, str(celsius))

app = tk.Tk()
app.title("Temperature Converter")

tk.Label(app, text="Celsius:").grid(row=0, column=0)
entry_celsius = tk.Entry(app)
entry_celsius.grid(row=0, column=1)

tk.Label(app, text="Fahrenheit:").grid(row=1, column=0)
entry_fahrenheit = tk.Entry(app)
entry_fahrenheit.grid(row=1, column=1)

tk.Button(app, text="Celsius to Fahrenheit", command=celsius_to_fahrenheit).grid(row=2, column=0)
tk.Button(app, text="Fahrenheit to Celsius", command=fahrenheit_to_celsius).grid(row=2, column=1)

app.mainloop()
