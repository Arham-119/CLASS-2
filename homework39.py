import tkinter as tk
from tkinter import messagebox

# Function to calculate simple and compound interest
def calculate_interest():
    try:
        p = float(entry_principal.get())
        t = float(entry_time.get())
        r = float(entry_rate.get())
        
        # Simple Interest Formula: (P * T * R) / 100
        si = (p * t * r) / 100
        
        # Compound Interest Formula: P * (1 + R/100)^T - P
        ci = p * (pow((1 + r / 100), t)) - p
        
        label_si_result.config(text=f"Simple Interest: ${si:.2f}")
        label_ci_result.config(text=f"Compound Interest: ${ci:.2f}")
        
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter valid numeric values for all fields.")

# 1. Create the main window
window = tk.Tk()
window.title("Age Calculator App")  # Title specified in the prompt requirement
window.geometry("400x400")
window.configure(bg="#F7FAFC")

# Title Label
title_label = tk.Label(
    window, 
    text="Interest Calculator", 
    font=("Arial", 16, "bold"), 
    bg="#F7FAFC", 
    fg="#2D3748"
)
title_label.pack(pady=15)

# Frame for Inputs (Side by side label and entry widgets for a cleaner layout)
form_frame = tk.Frame(window, bg="#F7FAFC")
form_frame.pack(pady=5)

# Principal Input
lbl_principal = tk.Label(form_frame, text="Principal ($):", font=("Arial", 11), bg="#F7FAFC", fg="#4A5568")
lbl_principal.grid(row=0, column=0, sticky="w", pady=8, padx=5)
entry_principal = tk.Entry(form_frame, font=("Arial", 11), width=15)
entry_principal.grid(row=0, column=1, pady=8, padx=5)

# Time (Years) Input
lbl_time = tk.Label(form_frame, text="Time (Years):", font=("Arial", 11), bg="#F7FAFC", fg="#4A5568")
lbl_time.grid(row=1, column=0, sticky="w", pady=8, padx=5)
entry_time = tk.Entry(form_frame, font=("Arial", 11), width=15)
entry_time.grid(row=1, column=1, pady=8, padx=5)

# Rate of Interest (%) Input
lbl_rate = tk.Label(form_frame, text="Rate of Interest (%):", font=("Arial", 11), bg="#F7FAFC", fg="#4A5568")
lbl_rate.grid(row=2, column=0, sticky="w", pady=8, padx=5)
entry_rate = tk.Entry(form_frame, font=("Arial", 11), width=15)
entry_rate.grid(row=2, column=1, pady=8, padx=5)

# Calculate Button
btn_calculate = tk.Button(
    window, 
    text="Calculate", 
    font=("Arial", 11, "bold"), 
    bg="#3182CE", 
    fg="white", 
    padx=15, 
    pady=5,
    command=calculate_interest
)
btn_calculate.pack(pady=15)

# Results Display Labels
label_si_result = tk.Label(
    window, 
    text="Simple Interest: $0.00", 
    font=("Arial", 12, "bold"), 
    bg="#F7FAFC", 
    fg="#2F855A"
)
label_si_result.pack(pady=5)

label_ci_result = tk.Label(
    window, 
    text="Compound Interest: $0.00", 
    font=("Arial", 12, "bold"), 
    bg="#F7FAFC", 
    fg="#2F855A"
)
label_ci_result.pack(pady=5)

# Start the application event loop
window.mainloop()