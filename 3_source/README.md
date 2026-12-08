# Rock Paper Scissor

A small Python 3 desktop game made with Tkinter. The player competes against the computer. The first to win 3 rounds wins; otherwise the match ends after 5 rounds. Completed matches are stored in `match_history.json`.

## Run on Linux
1. Open a terminal in this folder.
2. Check Python: `python3 --version`
3. Check Tkinter: `python3 -m tkinter`
4. If Tkinter is missing on Ubuntu/Debian, install it with: `sudo apt install python3-tk`
5. Run: `python3 rock_paper_scissor.py`

## Files
- `rock_paper_scissor.py` — application source code
- `requirements.md` — requirements document
- `architecture.md` — architecture diagram and component descriptions
- `test_log.md` — planned test cases; fill in actual results after testing
- `ai_usage_log.md` — AI prompt record template; update with prompts actually used
- `match_history.json` — created automatically after the first completed match

## Important
Run the program from the project folder so the JSON history file is stored there. The team must test the application and complete the test log before submission.
