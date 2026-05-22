import tkinter as tk
from tkinter import messagebox
from math import *

# Create the main window
root = tk.Tk()
root.title("Scientific Calculator")

# Define the input field
input_field = tk.Entry(root, width=30, borderwidth=5, font=('Arial', 14))
input_field.grid(row=0, column=0, columnspan=5, padx=10, pady=10)

# Function to update the input field
def button_click(value):
    current_text = input_field.get()
    input_field.delete(0, tk.END)
    input_field.insert(0, current_text + str(value))

# Function to clear the input field
def button_clear():
    input_field.delete(0, tk.END)

# Function to calculate the result
def button_equal():
    try:
        result = eval(input_field.get())
        input_field.delete(0, tk.END)
        input_field.insert(0, str(result))
    except Exception as e:
        messagebox.showerror("Error", "Invalid Input")

# Define the buttons
buttons = [
    '7', '8', '9', '/', 'C',
    '4', '5', '6', '*', 'sqrt',
    '1', '2', '3', '-', '^',
    '0', '.', '+', '=', 'pi'
]

row = 1
col = 0

for button in buttons:
    if button == 'C':
        tk.Button(root, text=button, padx=20, pady=20, command=button_clear).grid(row=row, column=col)
    elif button == '=':
        tk.Button(root, text=button, padx=20, pady=20, command=button_equal).grid(row=row, column=col)
    elif button == 'sqrt':
        tk.Button(root, text=button, padx=20, pady=20, command=lambda: button_click('sqrt(')).grid(row=row, column=col)
    elif button == '^':
        tk.Button(root, text=button, padx=20, pady=20, command=lambda: button_click('**')).grid(row=row, column=col)
    elif button == 'pi':
        tk.Button(root, text=button, padx=20, pady=20, command=lambda: button_click('pi')).grid(row=row, column=col)
    else:
        tk.Button(root, text=button, padx=20, pady=20, command=lambda b=button: button_click(b)).grid(row=row, column=col)
    
    col += 1
    if col > 4:
        col = 0
        row += 1

# Run the main event loop
root.mainloop()


