
import tkinter as tk

window = tk.Tk()
window.geometry("400x300")
window.title("Getting Started with Widgets")

label = tk.Label(window, text="Enter two numbers to calculate their product!")
label.pack(pady=10)

label1 = tk.Label(window, text="Enter the first number:")
label1.pack()

entry1 = tk.Entry(window)
entry1.pack()

label2 = tk.Label(window, text="Enter the second number:")
label2.pack()

entry2 = tk.Entry(window)
entry2.pack()

def calculate():
    num1 = float(entry1.get())
    num2 = float(entry2.get())
    result = num1 * num2
    result_label.config(text="Result: " + str(result))

button = tk.Button(window, text="Calculate Product", command=calculate)
button.pack(pady=10)

result_label = tk.Label(window, text="Result:")
result_label.pack()

window.mainloop()
