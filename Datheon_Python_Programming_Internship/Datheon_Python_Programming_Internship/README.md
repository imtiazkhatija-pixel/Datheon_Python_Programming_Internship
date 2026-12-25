# Datheon Python Programming Internship Projects

A collection of four Python projects developed as part of the Datheon Python Programming Internship.

These projects demonstrate practical Python programming concepts, problem-solving skills, file handling, GUI development, and basic automation.

## Projects

| File | Project | Main Python concepts |
|---|---|---|
| `Hangman GUI Game` | Terminal Hangman game | `random`,A graphical word-guessing game with different categories. , conditions |
| `portfolio.py` | Investment portfolio tracker | dictionaries, calculations, `csv`, file handling |
| `organizer.py` | Desktop file organizer | `pathlib`, `shutil`, exceptions, logging |
| `chatbot.py` | Rule-based FAQ chatbot | `json`, regular expressions, functions |

## Requirements

- Python 3.9 or newer
- VS Code, PyCharm, or any terminal
- No third-party packages are required

## How to run

Open this folder in VS Code. Open the terminal using **Terminal > New Terminal**.

Run any project:

```bash
python hangman.py
python portfolio.py
python organizer.py
python chatbot.py
```

On some Windows installations, use `py` instead of `python`.

## Project notes

### 1. Hangman GUI Game
File: hangman_gui.py
A graphical Hangman game developed using Python and Tkinter.
Features
•	Five categories: Countries, Fruits, Animals, Technology, and Sports.
•	Random word selection.
•	Interactive on-screen keyboard.
•	Visual Hangman drawing.
•	Six incorrect attempts allowed.
•	Motivational messages for correct and incorrect guesses.
•	Continue Playing and Exit options.
Run the Project
python hangman_gui.py


### 2. Portfolio Tracker
File: portfolio.py
Enter the ticker, purchase price, number of shares, and current price. The program calculates each holding's value and percentage gain or loss, then creates `portfolio_summary.csv`.

The prices in `data/sample_prices.csv` are sample/demo values only. They are not live stock quotes. You can enter the current price yourself. This is a programming exercise, not investment advice.

### 3. File Organizer
File: organizer.py
Enter the full path of the folder you want to organize. The program shows a preview first. Files move only after you type `yes`. It creates category folders and avoids overwriting files by adding a number to duplicate names.

**Important:** Test it first on a temporary folder containing copies of files, not your original Downloads folder.
Run the Project
python organizer.py

### 4. FAQ Chatbot
File: chatbot.py
The chatbot reads its questions and answers from `data/sample_faq.json`. The supplied FAQ content is kept in the dataset. It supports greetings, FAQ keyword matching, fallback replies, and exit commands.
Run the Project
python chatbot.py

## Generated files

- `portfolio_summary.csv` is created after running the portfolio tracker.
- `organizer.log` is created when the organizer records file activity.

These files are generated when the relevant scripts run.

## Suggested GitHub repository structure

Datheon_Python_Programming_Internship/
│
├── data/
│   ├── sample_faq.json
│   └── sample_prices.csv
│
├── chatbot.py
├── hangman_gui.py
├── organizer.py
├── portfolio.py
└── README.md


## Submission checklist

- [ ] Run and test all four Python scripts.
- [ ] Keep the README and `data` folder in the repository.
- [ ] Create a public repository named `Datheon_Python_Programming_Internship`.
- [ ] Upload the project files and commit the changes.
- [ ] Submit the repository URL, not just your GitHub profile URL.
