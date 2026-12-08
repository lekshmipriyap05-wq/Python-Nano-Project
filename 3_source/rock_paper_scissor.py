import tkinter as tk
from tkinter import messagebox
import random
import json
import os
from datetime import datetime

# ------------------------------------------------------------
# Rock Paper Scissor - MCA Python Lab Mini Project
# ------------------------------------------------------------

HISTORY_FILE = "match_history.json"
CHOICES = ["Rock", "Paper", "Scissors"]
TARGET_SCORE = 3
MAX_ROUNDS = 5

player_score = 0
computer_score = 0
round_number = 0
match_finished = False


def load_history():
    """Read saved match records. Return an empty list if no valid file exists."""
    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            records = json.load(file)
        return records if isinstance(records, list) else []
    except (OSError, json.JSONDecodeError):
        return []


def save_match(result):
    """Append the completed match to the JSON history file."""
    record = {
        "date": datetime.now().strftime("%d-%m-%Y %H:%M"),
        "player_score": player_score,
        "computer_score": computer_score,
        "rounds_played": round_number,
        "result": result
    }

    history = load_history()
    history.append(record)

    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            json.dump(history, file, indent=4)
        show_history()
    except OSError:
        messagebox.showerror(
            "File Error",
            "The match finished, but the history file could not be saved."
        )


def show_history():
    """Refresh the history list with newest matches at the top."""
    history_box.delete(0, tk.END)
    history = load_history()

    for record in reversed(history):
        line = (
            f"{record.get('date', 'Unknown date')} | "
            f"{record.get('player_score', 0)} - "
            f"{record.get('computer_score', 0)} | "
            f"{record.get('result', 'Unknown')}"
        )
        history_box.insert(tk.END, line)


def find_round_winner(player, computer):
    """Return Player, Computer or Draw for one round."""
    if player == computer:
        return "Draw"

    player_wins = (
        (player == "Rock" and computer == "Scissors")
        or (player == "Paper" and computer == "Rock")
        or (player == "Scissors" and computer == "Paper")
    )

    return "Player" if player_wins else "Computer"


def update_score_display():
    """Update the score and round labels."""
    score_label.config(
        text=f"Player: {player_score}       Computer: {computer_score}"
    )
    round_label.config(text=f"Round: {round_number} / {MAX_ROUNDS}")


def set_choice_buttons(enabled):
    """Enable or disable the three choice buttons."""
    state = tk.NORMAL if enabled else tk.DISABLED
    rock_button.config(state=state)
    paper_button.config(state=state)
    scissors_button.config(state=state)


def finish_match(result):
    """Display the final result, save it and stop further choices."""
    global match_finished
    match_finished = True

    if result == "WIN":
        result_label.config(text="Congratulations! You won the match!")
    elif result == "LOSS":
        result_label.config(text="The computer won the match.")
    else:
        result_label.config(text="The match is a draw.")

    set_choice_buttons(False)
    save_match(result)


def check_match_end():
    """Check whether someone reached 3 wins or all 5 rounds were played."""
    if player_score >= TARGET_SCORE:
        finish_match("WIN")
    elif computer_score >= TARGET_SCORE:
        finish_match("LOSS")
    elif round_number >= MAX_ROUNDS:
        if player_score > computer_score:
            finish_match("WIN")
        elif computer_score > player_score:
            finish_match("LOSS")
        else:
            finish_match("DRAW")


def play_round(player_choice):
    """Play one round after the user clicks a choice button."""
    global player_score, computer_score, round_number

    if match_finished:
        return

    computer_choice = random.choice(CHOICES)
    round_number += 1
    winner = find_round_winner(player_choice, computer_choice)

    if winner == "Player":
        player_score += 1
        round_message = "You won this round!"
    elif winner == "Computer":
        computer_score += 1
        round_message = "The computer won this round."
    else:
        round_message = "This round is a draw."

    computer_label.config(text=f"Computer chose: {computer_choice}")
    result_label.config(
        text=f"You chose {player_choice}. {round_message}"
    )

    update_score_display()
    check_match_end()


def new_match():
    """Reset the current scores and allow the user to play again."""
    global player_score, computer_score, round_number, match_finished

    player_score = 0
    computer_score = 0
    round_number = 0
    match_finished = False

    computer_label.config(text="Computer: Waiting for your choice...")
    result_label.config(text="Choose Rock, Paper or Scissors.")
    update_score_display()
    set_choice_buttons(True)


# ------------------------- GUI -------------------------------

root = tk.Tk()
root.title("Rock Paper Scissor")
root.geometry("680x650")
root.resizable(False, False)
root.configure(bg="#edf4fa")

title_label = tk.Label(
    root,
    text="ROCK  •  PAPER  •  SCISSOR",
    font=("Arial", 22, "bold"),
    bg="#edf4fa",
    fg="#17456b"
)
title_label.pack(pady=(18, 6))

instruction_label = tk.Label(
    root,
    text="First player to win 3 rounds wins. Maximum 5 rounds.",
    font=("Arial", 11),
    bg="#edf4fa",
    fg="#34495e"
)
instruction_label.pack(pady=4)

score_label = tk.Label(
    root,
    text="Player: 0       Computer: 0",
    font=("Arial", 17, "bold"),
    bg="#edf4fa",
    fg="#117864"
)
score_label.pack(pady=(16, 4))

round_label = tk.Label(
    root,
    text=f"Round: 0 / {MAX_ROUNDS}",
    font=("Arial", 12),
    bg="#edf4fa"
)
round_label.pack()

button_frame = tk.Frame(root, bg="#edf4fa")
button_frame.pack(pady=22)

rock_button = tk.Button(
    button_frame,
    text="ROCK",
    width=13,
    font=("Arial", 12, "bold"),
    bg="#2874a6",
    fg="white",
    command=lambda: play_round("Rock")
)
rock_button.grid(row=0, column=0, padx=7)

paper_button = tk.Button(
    button_frame,
    text="PAPER",
    width=13,
    font=("Arial", 12, "bold"),
    bg="#239b56",
    fg="white",
    command=lambda: play_round("Paper")
)
paper_button.grid(row=0, column=1, padx=7)

scissors_button = tk.Button(
    button_frame,
    text="SCISSOR",
    width=13,
    font=("Arial", 12, "bold"),
    bg="#ca6f1e",
    fg="white",
    command=lambda: play_round("Scissors")
)
scissors_button.grid(row=0, column=2, padx=7)

computer_label = tk.Label(
    root,
    text="Computer: Waiting for your choice...",
    font=("Arial", 12),
    bg="#edf4fa"
)
computer_label.pack(pady=7)

result_label = tk.Label(
    root,
    text="Choose Rock, Paper or Scissors.",
    font=("Arial", 13, "bold"),
    bg="#edf4fa",
    fg="#7d3c98",
    wraplength=600
)
result_label.pack(pady=12)

new_match_button = tk.Button(
    root,
    text="NEW MATCH",
    width=18,
    font=("Arial", 11, "bold"),
    bg="#17456b",
    fg="white",
    command=new_match
)
new_match_button.pack(pady=8)

history_title = tk.Label(
    root,
    text="MATCH HISTORY",
    font=("Arial", 14, "bold"),
    bg="#edf4fa",
    fg="#17456b"
)
history_title.pack(pady=(15, 5))

history_frame = tk.Frame(root, bg="#edf4fa")
history_frame.pack(padx=25, fill="x")

history_scrollbar = tk.Scrollbar(history_frame)
history_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

history_box = tk.Listbox(
    history_frame,
    height=8,
    width=78,
    font=("Courier", 9),
    yscrollcommand=history_scrollbar.set
)
history_box.pack(side=tk.LEFT, fill="both", expand=True)
history_scrollbar.config(command=history_box.yview)

show_history()
root.mainloop()
