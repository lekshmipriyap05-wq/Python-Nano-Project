# REQUIREMENTS DOCUMENT
## Project Title: Rock Paper Scissor

**Course:** Programming Lab in Python (MCA, Semester 1)  
**Application type:** Single-window Python desktop GUI  
**Language/UI:** Python 3 and Tkinter  
**Storage:** JSON file (no database)

### 1. Purpose
The application allows one user to play Rock Paper Scissor against the computer. It displays round results and scores, ends a match according to the rules below, and stores completed match records in a local JSON file.

### 2. Users
- Primary user: a student or casual player using the desktop application.
- No account or login is required.

### 3. Functional requirements
| ID | Requirement |
|---|---|
| FR-01 | The application shall show Rock, Paper and Scissor choice buttons. |
| FR-02 | When the user selects a choice, the computer shall select one of the three choices randomly. |
| FR-03 | The application shall determine whether the round is won by the player, won by the computer, or drawn. |
| FR-04 | The application shall update and display both scores and the round number. |
| FR-05 | A match shall end when either side wins 3 rounds, or after 5 rounds. If the scores are equal after 5 rounds, the match is a draw. |
| FR-06 | After a match ends, the application shall disable the choice buttons until New Match is selected. |
| FR-07 | The application shall save the date, scores, rounds played and final result in `match_history.json`. |
| FR-08 | The application shall display saved matches, with the newest match first. |
| FR-09 | The New Match button shall reset scores and round count without deleting match history. |

### 4. Business rules
- Rock defeats Scissors.
- Scissors defeats Paper.
- Paper defeats Rock.
- Equal choices result in a draw and neither score increases.
- The match ends as soon as either player reaches 3 round wins.
- If neither side reaches 3 wins by the end of round 5, the higher score wins; equal scores produce a draw.

### 5. Inputs and outputs
**Inputs:** User's button selection (Rock, Paper or Scissor).  
**Outputs:** Computer choice, round result, player/computer scores, match result and match history.  
**File input/output:** Reads and writes `match_history.json`.

### 6. Non-functional requirements and constraints
- Use Python 3 and built-in modules only: `tkinter`, `random`, `json`, `os`, and `datetime`.
- Use one main window.
- Use lists and dictionaries for choices and match records.
- No database, login, web server, internet/API calls, machine learning or third-party packages.
- The application should be simple enough to demonstrate in approximately two minutes.
- Target source size: approximately 150–300 lines.

### 7. Assumptions
- One person plays against the computer on one computer.
- Match history is stored in the folder from which the program is launched.
- If the history file is missing or contains invalid JSON, the application starts with an empty history.
- If saving fails, the match still ends and an error message is shown.
