import random
import tkinter as tk
from tkinter import messagebox

OPTIONS = ["Rock", "Paper", "Scissors"]

class RockPaperScissorsApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("420x320")
        self.root.resizable(False, False)

        self.user_score = 0
        self.computer_score = 0
        self.tie_score = 0

        self.create_widgets()

    def create_widgets(self):
        title_label = tk.Label(self.root, text="Rock, Paper, Scissors", font=("Arial", 18, "bold"))
        title_label.pack(pady=10)

        self.status_label = tk.Label(self.root, text="Choose your move:", font=("Arial", 12))
        self.status_label.pack(pady=8)

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        rock_button = tk.Button(button_frame, text="Rock", width=10, command=lambda: self.play("Rock"))
        rock_button.grid(row=0, column=0, padx=8)

        paper_button = tk.Button(button_frame, text="Paper", width=10, command=lambda: self.play("Paper"))
        paper_button.grid(row=0, column=1, padx=8)

        scissors_button = tk.Button(button_frame, text="Scissors", width=10, command=lambda: self.play("Scissors"))
        scissors_button.grid(row=0, column=2, padx=8)

        self.result_label = tk.Label(self.root, text="", font=("Arial", 12), fg="blue")
        self.result_label.pack(pady=10)

        self.score_label = tk.Label(self.root, text=self.get_score_text(), font=("Arial", 12))
        self.score_label.pack(pady=10)

        reset_button = tk.Button(self.root, text="Reset Game", command=self.reset_game)
        reset_button.pack(pady=10)

    def get_score_text(self):
        return f"You: {self.user_score}   Computer: {self.computer_score}   Ties: {self.tie_score}"

    def play(self, user_choice):
        computer_choice = random.choice(OPTIONS)
        winner = self.determine_winner(user_choice, computer_choice)

        if winner == "user":
            self.user_score += 1
            result_text = f"You win! {user_choice} beats {computer_choice}."
        elif winner == "computer":
            self.computer_score += 1
            result_text = f"Computer wins! {computer_choice} beats {user_choice}."
        else:
            self.tie_score += 1
            result_text = f"It's a tie! You both chose {user_choice}."

        self.status_label.config(text=f"Computer chose: {computer_choice}")
        self.result_label.config(text=result_text)
        self.score_label.config(text=self.get_score_text())

    def determine_winner(self, user, computer):
        if user == computer:
            return "tie"
        if (
            (user == "Rock" and computer == "Scissors") or
            (user == "Scissors" and computer == "Paper") or
            (user == "Paper" and computer == "Rock")
        ):
            return "user"
        return "computer"

    def reset_game(self):
        self.user_score = 0
        self.computer_score = 0
        self.tie_score = 0
        self.status_label.config(text="Choose your move:")
        self.result_label.config(text="")
        self.score_label.config(text=self.get_score_text())


if __name__ == "__main__":
    root = tk.Tk()
    app = RockPaperScissorsApp(root)

root.mainloop()