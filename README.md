# Nutrion-Tracker
Tracks macros and stores them so you can return a given food or date

## Description:
Used to track nutrions of variety of foods and stored for you in a file. Helps track macros and hit daily goals.

## Features:
- Log food entries
- Remove a food entry
- Search for foods nutrional facts
- Return a food entry

## Technology Used:
CSV, pytest, python

## Installation:
Clone the repository:

```bash
git clone https://github.com/ahmedslick1/Nutrion-Tracker.git
cd Nutrion-Tracker
```

Create and activate a virtual environment (macOS/Linux):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage
Run the application from the project directory:

```bash
python main.py
```

Select an option from the menu to log, remove,
search, or summarize nutritional information.

## Project Structure:
Nutrion-Tracker/
├── main.py
├── log.py
├── remove.py
├── ret.py
├── summary.py
├── constants.py
├── tests/
│   ├── test_log.py
│   ├── test_remove.py
│   ├── test_ret.py
│   └── test_summary.py
├── requirements.txt
├── .gitignore
└── README.md

## Testing:
Run all automated tests:

```bash
python -m pytest
```

The tests verify input validation, food logging,
entry removal, food searches, and nutritional summaries.

## Future Updates:
- Implement a graphical user interface (GUI).
- Integrate pandas for nutritional data analysis.
- Add visualizations to track nutritional trends.
