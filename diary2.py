"""Functions for the diary project."""

import json


def add_entry(entries, entry_num, date, time, entry):
    """Add an entry to the diary."""
    new_entry = {
        "entry_num": entry_num,
        "date": date,
        "time": time,
        "entry": entry
    }

    entries.append(new_entry)


def save_entries(filename, entries):
    """Save diary entries to a JSON file."""
    with open(filename, "w") as file:
        json.dump(entries, file, indent=4)


def load_entries(filename):
    """Read diary entries from a JSON file."""
    try:
        with open(filename, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def count_entries(entries):
    """Count the number of diary entries."""
    return len(entries)


def get_next_entry_num(entries):
    """Find the next entry number."""
    if len(entries) == 0:
        return 1

    return entries[-1]["entry_num"] + 1


def find_entries_by_date(entries, date):
    """Find entries that match a date."""
    matching_entries = []

    for entry in entries:
        if entry["date"] == date:
            matching_entries.append(entry)

    return matching_entries


def find_entries_by_keyword(entries, keyword):
    """Find entries containing a word or phrase."""
    matching_entries = []

    for entry in entries:
        if keyword.lower() in entry["entry"].lower():
            matching_entries.append(entry)

    return matching_entries


def count_entries_by_date(entries, date):
    """Count entries that match a date."""
    total = 0

    for entry in entries:
        if entry["date"] == date:
            total += 1

    return total


def count_by_date(entries):
    """Count diary entries for each date."""
    date_counts = {}

    for entry in entries:
        date = entry["date"]

        if date in date_counts:
            date_counts[date] += 1
        else:
            date_counts[date] = 1

    return date_counts
