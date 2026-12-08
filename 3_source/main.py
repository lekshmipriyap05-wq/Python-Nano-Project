
import tkinter as tk
from tkinter import messagebox
from logic import Game, CHOICES


class RPSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Rock Paper Scissors - Best of 5")
        self.root.geometry("500x600")
        self.root.resizable(False, False)

        self.game = Game()
        self.finished = False

        tk.Label(
            root, text="Rock - Paper - Scissors",
            font=("Arial", 20, "bold")
        ).pack(pady=15)

        self.score_label = tk.Label(
            root, text="Player: 0 | Computer: 0",
            font=("Arial", 15)
        )
        self.score_label.pack(pady=10)

        self.round_label = tk.Label(root, text="Round 0 / 5")
        self.round_label.pack()

        self.result_label = tk.Label(
            root, text="Choose your move!",
            font=("Arial", 14), wraplength=400
        )
        self.result_label.pack(pady=20)

        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)

        for choice in CHOICES:
            tk.Button(
                button_frame, text=choice, width=10,
                font=("Arial", 12),
                command=lambda c=choice: self.play(c)
            ).pack(side=tk.LEFT, padx=5)

        tk.Button(
            root, text="Restart Game",
            command=self.restart
        ).pack(pady=10)

        tk.Label(
            root, text="Match History",
            font=("Arial", 15, "bold")
        ).pack(pady=10)

        self.history_box = tk.Listbox(root, width=60, height=10)
        self.history_box.pack(pady=5)

        self.load_history()

    def play(self, player):
        if self.finished:
            return

        computer, outcome = self.game.play_round(player)

        self.result_label.config(
            text=f"You: {player} | Computer: {computer}\n{outcome}"
        )

        self.score_label.config(
            text=f"Player: {self.game.player_score} | "
                 f"Computer: {self.game.computer_score}"
        )

        self.round_label.config(
            text=f"Round {self.game.round_no} / 5"
        )

        if self.game.round_no == 5:
            self.finished = True
            winner = self.game.finish_match()

            self.result_label.config(
                text=f"Match Result: {winner}"
            )

            self.load_history()
            messagebox.showinfo("Match Finished", winner)

    def load_history(self):
        self.history_box.delete(0, tk.END)

        for match in self.game.load_history():
            line = (
                f"{match['date']} | "
                f"{match['player_score']} - "
                f"{match['computer_score']} | "
                f"{match['winner']}"
            )
            self.history_box.insert(tk.END, line)

    def restart(self):
        self.game.restart()
        self.finished = False

        self.score_label.config(text="Player: 0 | Computer: 0")
        self.round_label.config(text="Round 0 / 5")
        self.result_label.config(text="Choose your move!")


root = tk.Tk()
app = RPSApp(root)
root.mainloop()
