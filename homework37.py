
import tkinter as tk
from datetime import date

window = tk.Tk()
window.geometry("400x400")
window.title("Age Calculator App")

title = tk.Label(window, text="Age Calculator", font=("Arial", 18, "bold"))
title.pack(pady=15)

frame = tk.Frame(window)
frame.pack(pady=10)

tk.Label(frame, text="Name:").grid(row=0, column=0, padx=10, pady=8)
name_entry = tk.Entry(frame)
name_entry.grid(row=0, column=1, pady=8)

tk.Label(frame, text="Date:").grid(row=1, column=0, padx=10, pady=8)
day_entry = tk.Entry(frame)
day_entry.grid(row=1, column=1, pady=8)

tk.Label(frame, text="Month:").grid(row=2, column=0, padx=10, pady=8)
month_entry = tk.Entry(frame)
month_entry.grid(row=2, column=1, pady=8)

tk.Label(frame, text="Year:").grid(row=3, column=0, padx=10, pady=8)
year_entry = tk.Entry(frame)
year_entry.grid(row=3, column=1, pady=8)

def calculate_age():
    try:
        name = name_entry.get()
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        birth_date = date(year, month, day)
        today = date.today()

        age = today.year - birth_date.year

        if (today.month, today.day) < (birth_date.month, birth_date.day):
            age -= 1

        if age < 0:
            result_label.config(text="Invalid birth date!")
        else:
            result_label.config(text=f"Hello {name}! Your age is {age} years.")

    except ValueError:
        result_label.config(text="Please enter valid information!")

button = tk.Button(window, text="Calculate Age", command=calculate_age)
button.pack(pady=15)

result_label = tk.Label(window, text="", font=("Arial", 11))
result_label.pack(pady=10)

window.mainloop()
