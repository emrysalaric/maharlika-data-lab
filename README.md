# DataLab Python v0.1

This is the Python version of the beginner DataLab project.

## Requirements

Python 3.x.

The project uses only Python's standard library, so you do NOT need to install pandas, Flask, or other packages.

## Run

Open a terminal in this folder and run:

```bash
python datalab.py
```

If `python` does not work on Windows, try:

```bash
py datalab.py
```

A desktop DataLab window should open.

## What it teaches

This project is intentionally simple. Study these ideas:

- Variables
- Lists
- Dictionaries
- Functions
- Loops
- `if` statements
- Reading CSV files
- Calculating totals
- Filtering data
- Basic data analysis
- Building a simple graphical interface with Tkinter

## Architecture

```text
CSV / sample data
       ↓
Python
       ↓
Data processing
 ├── metrics
 ├── search
 ├── filtering
 └── insights
       ↓
Tkinter dashboard
```

## Next challenges

1. Add a new metric for reply rate.
2. Add sorting by meetings.
3. Add a "Reset" button.
4. Add a simple chart.
5. Save filtered results to a new CSV.
6. Rebuild the project without looking at this code.

The goal is not to keep using this exact project. The goal is to understand how a data application works.
