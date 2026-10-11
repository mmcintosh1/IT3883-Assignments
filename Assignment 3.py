
# Program Name: Assignment3.py
# Course: IT3883
# Student Name: Mario Mcintosh
# Assignment Number: Assignment 3
# Due Date: 10/10/26
# Purpose: This program creates a GUI that converts Miles
# per Gallon (MPG) into Kilometers per Liter (km/L).
# The result updates automatically as the user types.
# Resources: Python documentation and course materials.

import tkinter as tk

# Conversion factor from MPG to km/L
CONVERSION_FACTOR = 0.425143707

# Function to update the conversion automatically
def convert_mpg(*args):
    try:
        mpg = float(mpg_input.get())
        km_l = mpg * CONVERSION_FACTOR
        result.set(f"{km_l:.4f}")
    except ValueError:
        # Handle letters and empty input without crashing
        result.set("")

# Create the main GUI window
window = tk.Tk()
window.title("MPG to km/L Converter")
window.geometry("400x220")
window.resizable(False, False)

# Create variables to store input and output
mpg_input = tk.StringVar()
result = tk.StringVar()

# Create the title
title_label = tk.Label(
    window,
    text="Fuel Economy Converter",
    font=("Arial", 16, "bold")
)
title_label.pack(pady=15)

# Create MPG input label
mpg_label = tk.Label(window, text="Miles per Gallon (MPG):")
mpg_label.pack()

# Create the MPG entry box
mpg_entry = tk.Entry(
    window,
    textvariable=mpg_input,
    font=("Arial", 12),
    justify="center"
)
mpg_entry.pack(pady=5)

# Create the result label
result_label = tk.Label(window, text="Kilometers per Liter (km/L):")
result_label.pack()

# Display the converted result
result_display = tk.Label(
    window,
    textvariable=result,
    font=("Arial", 14, "bold"),
    fg="blue"
)
result_display.pack(pady=10)

# Update result whenever the input changes
mpg_input.trace_add("write", convert_mpg)

# Keep the GUI window running
window.mainloop()
