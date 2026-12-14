import tkinter as tk


def check_strength(*args):
    password = password_var.get()
    length = len(password)

    if length == 0:
        strength_var.set("")
        strength_label.config(fg="black")
        return

    if length > 12:
        strength_var.set("Very Strong")
        strength_label.config(fg="dark green")
    elif length > 8:
        strength_var.set("Strong")
        strength_label.config(fg="light green")
    elif length >= 6:
        strength_var.set("Medium")
        strength_label.config(fg="yellow")
    else:
        strength_var.set("Weak")
        strength_label.config(fg="red")


root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")
root.configure(bg="alice blue")

title_label = tk.Label(
    root,
    text="Password Length Checker",
    font=("Arial", 16, "bold"),
    bg="alice blue",
    fg="navy",
)
title_label.pack(pady=(30, 10))

prompt_label = tk.Label(
    root,
    text="Enter a password:",
    font=("Arial", 11),
    bg="alice blue",
    fg="black",
)
prompt_label.pack(pady=(5, 5))

password_var = tk.StringVar()
password_var.trace_add("write", check_strength)

password_entry = tk.Entry(
    root,
    textvariable=password_var,
    font=("Arial", 12),
    width=25,
    bd=2,
    relief="groove",
)
password_entry.pack(pady=5)
password_entry.focus()

strength_var = tk.StringVar()
strength_label = tk.Label(
    root,
    textvariable=strength_var,
    font=("Arial", 14, "bold"),
    bg="slate gray",
    width=15,
)
strength_label.pack(pady=20)

guide_label = tk.Label(
    root,
    text=(
        "Length Rules:\n"
        "<= 5: Weak (Red)\n"
        "6-8: Medium (Yellow)\n"
        "> 8: Strong (Light Green)\n"
        "> 12: Very Strong (Dark Green)"
    ),
    font=("Arial", 10),
    bg="white",
    fg="black",
    bd=1,
    relief="solid",
    padx=15,
    pady=10,
)
guide_label.pack(pady=10)

root.mainloop()