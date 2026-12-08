
import random
import json
import os
from datetime import datetime

CHOICES = ["Rock", "Paper", "Scissors"]

# Data folder path
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
FILE = os.path.join(DATA_DIR, "match_history.json")


class Game:
    def __init__(self):
        self.player_score = 0
        self.computer_score = 0
        self.round_no = 0

    def play_round(self, player):
        computer = random.choice(CHOICES)
        self.round_no += 1

        if player == computer:
            outcome = "Draw"
        elif (player == "Rock" and computer == "Scissors") or \
             (player == "Paper" and computer == "Rock") or \
             (player == "Scissors" and computer == "Paper"):
            outcome = "You win this round!"
            self.player_score += 1
        else:
            outcome = "Computer wins this round!"
            self.computer_score += 1

        return computer, outcome

    def finish_match(self):
        if self.player_score > self.computer_score:
            winner = "Player"
        elif self.computer_score > self.player_score:
            winner = "Computer"
        else:
            winner = "Draw"

        match = {
            "date": datetime.now().strftime("%d-%m-%Y %H:%M"),
            "player_score": self.player_score,
            "computer_score": self.computer_score,
            "winner": winner
        }

        self.save_match(match)
        return winner

    def save_match(self, match):
        os.makedirs(DATA_DIR, exist_ok=True)
        history = self.load_history()

        history.append(match)

        with open(FILE, "w") as f:
            json.dump(history, f, indent=4)

    def load_history(self):
        if os.path.exists(FILE):
            try:
                with open(FILE, "r") as f:
                    return json.load(f)
            except (json.JSONDecodeError, OSError):
                return []
        return []

    def restart(self):
        self.player_score = 0
        self.computer_score = 0
        self.round_no = 0
