import tkinter as tk
import random

class RockPaperScissors:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors")
        self.root.geometry("400x400")
        self.root.resizable(False, False)

        # Scores
        self.user_score = 0
        self.computer_score = 0

        # Title
        self.title_label = tk.Label(root, text="Rock Paper Scissors Game",
                                    font=("Arial", 16, "bold"))
        self.title_label.pack(pady=10)

        # Result Label
        self.result_label = tk.Label(root, text="Make your move!",
                                     font=("Arial", 12))
        self.result_label.pack(pady=10)

        # Score Label
        self.score_label = tk.Label(root,
                                    text="User: 0  |  Computer: 0",
                                    font=("Arial", 12))
        self.score_label.pack(pady=10)

        # Buttons Frame
        self.button_frame = tk.Frame(root)
        self.button_frame.pack(pady=20)

        self.rock_button = tk.Button(self.button_frame, text="Rock",
                                     width=10, command=lambda: self.play("Rock"))
        self.rock_button.grid(row=0, column=0, padx=5)

        self.paper_button = tk.Button(self.button_frame, text="Paper",
                                      width=10, command=lambda: self.play("Paper"))
        self.paper_button.grid(row=0, column=1, padx=5)

        self.scissors_button = tk.Button(self.button_frame, text="Scissors",
                                         width=10, command=lambda: self.play("Scissors"))
        self.scissors_button.grid(row=0, column=2, padx=5)

        # Reset Button
        self.reset_button = tk.Button(root, text="Reset Game",
                                      command=self.reset_game)
        self.reset_button.pack(pady=10)

    def play(self, user_choice):
        choices = ["Rock", "Paper", "Scissors"]
        computer_choice = random.choice(choices)

        result = ""

        if user_choice == computer_choice:
            result = "It's a Tie!"
        elif (user_choice == "Rock" and computer_choice == "Scissors") or \
             (user_choice == "Paper" and computer_choice == "Rock") or \
             (user_choice == "Scissors" and computer_choice == "Paper"):
            result = "You Win!"
            self.user_score += 1
        else:
            result = "Computer Wins!"
            self.computer_score += 1

        self.result_label.config(
            text=f"You chose {user_choice} | Computer chose {computer_choice}\n{result}"
        )

        self.score_label.config(
            text=f"User: {self.user_score}  |  Computer: {self.computer_score}"
        )

    def reset_game(self):
        self.user_score = 0
        self.computer_score = 0
        self.result_label.config(text="Make your move!")
        self.score_label.config(text="User: 0  |  Computer: 0")


if __name__ == "__main__":
    root = tk.Tk()
    game = RockPaperScissors(root)
    root.mainloop()