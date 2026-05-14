import tkinter as tk
import random

# Main window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("300x250")

# Choices
choices = ["Rock", "Paper", "Scissors"]

# Result label
result_label = tk.Label(root, text="Choose Rock, Paper, or Scissors!", font=("Arial", 12))
result_label.pack(pady=20)

# Function to play
def play(user_choice):
    bot_choice = random.choice(choices)

    if user_choice == bot_choice:
        result = "It's a Tie!"
    elif (
        (user_choice == "Rock" and bot_choice == "Scissors") or
        (user_choice == "Paper" and bot_choice == "Rock") or
        (user_choice == "Scissors" and bot_choice == "Paper")
    ):
        result = "You Win!"
    else:
        result = "Bot Wins!"

    result_label.config(
        text=f"You: {user_choice}\nBot: {bot_choice}\n{result}"
    )

# Buttons
rock_button = tk.Button(root, text="Rock", width=15, command=lambda: play("Rock"))
rock_button.pack(pady=5)

paper_button = tk.Button(root, text="Paper", width=15, command=lambda: play("Paper"))
paper_button.pack(pady=5)

scissors_button = tk.Button(root, text="Scissors", width=15, command=lambda: play("Scissors"))
scissors_button.pack(pady=5)

# Run window
root.mainloop()