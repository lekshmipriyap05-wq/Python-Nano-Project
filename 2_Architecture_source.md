flowchart TB
    U["USER<br/>Select a choice • Click New Match • View score and match history"]

    subgraph P["PRESENTATION LAYER - main.py (Tkinter UI)"]
        direction LR
        W["Main Tkinter window"] --> B["Choice buttons<br/>FR01, FR02"] --> S["Score and round labels<br/>FR05"] --> R["Round / final result<br/>FR04, FR07"] --> H["New Match + History<br/>FR09, FR10"]
    end

    subgraph L["LOGIC LAYER - logic.py (Game class)"]
        direction LR
        V["Game class<br/>Validate choice"] --> C["Random computer choice<br/>FR03"] --> N["Winner calculation<br/>FR04"] --> Q["Update scores / rounds<br/>FR05"] --> E["Check match end<br/>FR06"] --> X["Reset / save / load<br/>FR08, FR09, FR10"]
    end

    subgraph D["DATA LAYER"]
        direction LR
        M["In-memory data: choices list • history list • match dictionaries • scores"]
        J["data/match_history.json<br/>Read previous matches (FR09) • Write completed matches (FR08)"]
    end

    U -->|"Player selection"| B
    B -->|"Selected choice"| V
    V -->|"Lists / dictionaries"| M
    C --> N
    N -->|"Update round winner"| Q
    Q -->|"Displayed score"| S
    E -->|"Displayed result"| R
    H -->|"New match / history"| U
    H -->|"Reset / history request"| X
    X -->|"Match records"| M
    X -->|"Save completed matches"| J
    J -->|"Loaded history"| X
