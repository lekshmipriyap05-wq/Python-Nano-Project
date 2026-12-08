# TEST LOG
## Project: Rock Paper Scissor

**Important:** These are planned test cases. Run them on the submitted computer and fill in the Actual Result and Status columns from your own test. Do not claim a test passed until it has been performed.

| Test ID | Test / Action | Expected result | Actual result (fill after running) | Status |
|---|---|---|---|---|
| T-01 | Launch `python3 rock_paper_scissor.py` | Main game window opens without an error. | | Not run |
| T-02 | Select each of Rock, Paper and Scissor | The selected choice is shown and the computer makes a random choice. | | Not run |
| T-03 | Check Rock vs Scissors in the winner logic | Player wins the round. | | Not run |
| T-04 | Check Scissors vs Paper in the winner logic | Player wins the round. | | Not run |
| T-05 | Check Paper vs Rock in the winner logic | Player wins the round. | | Not run |
| T-06 | Give both sides the same choice | Round is a draw and neither score increases. | | Not run |
| T-07 | Play until player reaches 3 wins | Match ends as WIN and choice buttons are disabled. | | Not run |
| T-08 | Play until computer reaches 3 wins | Match ends as LOSS and choice buttons are disabled. | | Not run |
| T-09 | Complete 5 rounds without either side reaching 3 wins | Higher score wins; equal scores produce DRAW. | | Not run |
| T-10 | Complete a match and inspect `match_history.json` | A record containing date, scores, rounds and result is saved. | | Not run |
| T-11 | Close and reopen the application | Previously saved matches appear in history. | | Not run |
| T-12 | Click New Match after a completed match | Scores and round reset; history remains visible. | | Not run |

### Test environment
- Operating system: ____________________
- Python version (`python3 --version`): ____________________
- Tester(s): ____________________
- Test date: ____________________

### Notes / defects found
Record any unexpected behaviour and the correction made:
1. ______________________________________________
2. ______________________________________________
