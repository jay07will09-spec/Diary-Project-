# Diary Project

A beginner Python diary program. The user can add diary entries with a
manually entered date and an automatic saved timestamp, view saved entries,
search entries by date, search entries by keywords pytand count entries.

## Files

- `main2.py`: menu and user input/output.
- `diary2.py`: diary functions and file reading/writing.
- `test_diary.py`: pytest tests for the diary functions.
- `diary_entries.json`: created automatically when the first entry is saved.

## Features
- Add dairy entries with a manuall date entered 
- Saves the time automatically 
- Views all saved enteries
- Search by date
- Search by keywords
- Count the number of entries on a specifec date 
- Show total number of entries of each date 
- Save and load the entries using a JSON file.
## Run

Run `main2.py` with Python. The program creates `diary_entries.json` in the
same folder when the first entry is saved. 

## Test

Run `pytest` in the project folder to test the diary functions.

## Data format

`diary_entries.json` is a JSON file. It stores diary entries as a list of dictionaries. Each entry includes an entry number, date, time, and entry text. This lets the program save and reload entries, including entry text that contains punctuation.