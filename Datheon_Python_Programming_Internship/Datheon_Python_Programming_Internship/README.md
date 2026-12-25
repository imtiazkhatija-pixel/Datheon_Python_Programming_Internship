# Datheon Python Programming Internship Projects

A beginner-friendly portfolio containing all four tasks from the program.

## Projects

| File | Project | Main Python concepts |
|---|---|---|
| `hangman.py` | Terminal Hangman game | `random`, sets, loops, conditions |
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

### 1. Hangman
A random word is selected from a built-in word list. The player gets six incorrect guesses. Repeated guesses do not reduce the remaining attempts.

### 2. Portfolio Tracker
Enter the ticker, purchase price, number of shares, and current price. The program calculates each holding's value and percentage gain or loss, then creates `portfolio_summary.csv`.

The prices in `data/sample_prices.csv` are sample/demo values only. They are not live stock quotes. You can enter the current price yourself. This is a programming exercise, not investment advice.

### 3. File Organizer
Enter the full path of the folder you want to organize. The program shows a preview first. Files move only after you type `yes`. It creates category folders and avoids overwriting files by adding a number to duplicate names.

**Important:** Test it first on a temporary folder containing copies of files, not your original Downloads folder.

### 4. FAQ Chatbot
The chatbot reads its questions and answers from `data/sample_faq.json`. The supplied FAQ content is kept in the dataset. It supports greetings, FAQ keyword matching, fallback replies, and exit commands.

## Generated files

- `portfolio_summary.csv` is created after running the portfolio tracker.
- `organizer.log` is created when the organizer records file activity.

These files are generated when the relevant scripts run.

## Suggested GitHub repository structure

```text
Datheon_Python_Programming_Internship/
│
├── hangman.py
├── portfolio.py
├── organizer.py
├── chatbot.py
├── README.md
└── data/
    ├── sample_faq.json
    └── sample_prices.csv
```

## Submission checklist

- [ ] Run and test all four Python scripts.
- [ ] Keep the README and `data` folder in the repository.
- [ ] Create a public repository named `Datheon_Python_Programming_Internship`.
- [ ] Upload the project files and commit the changes.
- [ ] Submit the repository URL, not just your GitHub profile URL.
