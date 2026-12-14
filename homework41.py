import random
import tkinter as tk

root = tk.Tk()
root.geometry("400x400")
root.title("Length Converter App")

OPTIONS = ["rock", "paper", "scissors"]


def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "It's a tie!"
    wins = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper",
    }
    if wins[user_choice] == computer_choice:
        return "You win!"
    return "Computer wins!"


def play(user_choice):
    computer_choice = random.choice(OPTIONS)
    result = determine_winner(user_choice, computer_choice)
    result_label.config(
        text=(
            f"You chose: {user_choice.capitalize()}\n"
            f"Computer chose: {computer_choice.capitalize()}\n\n"
            f"{result}"
        )
    )


prompt_label = tk.Label(
    root,
    text="Choose Rock, Paper, or Scissors:",
    font=("Arial", 13, "bold"),
    pady=20,
)
prompt_label.pack()

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

for choice in OPTIONS:
    btn = tk.Button(
        button_frame,
        text=choice.capitalize(),
        width=10,
        font=("Arial", 11),
        command=lambda c=choice: play(c),
    )
    btn.pack(side=tk.LEFT, padx=6)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12),
    pady=25,
)
result_label.pack()

root.mainloop()