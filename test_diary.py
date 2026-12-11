
"""Tests for the diary project."""

from diary2 import (
    add_entry,
    save_entries,
    load_entries,
    count_entries,
    get_next_entry_num,
    find_entries_by_date,
    find_entries_by_keyword,
    count_entries_by_date,
    count_by_date
)


def test_add_entry():
    """Test adding a diary entry."""
    entries = []

    add_entry(entries, 1, "12-10-2026", "10:00 AM", "Went shopping.")

    assert len(entries) == 1
    assert entries[0]["entry_num"] == 1
    assert entries[0]["date"] == "12-10-2026"
    assert entries[0]["entry"] == "Went shopping."


def test_save_entries(tmp_path):
    """Test saving diary entries."""
    filename = tmp_path / "diary.json"
    entries = [
        {"entry_num": 1, "date": "12-10-2026",
         "time": "10:00 AM", "entry": "Went shopping."}
    ]

    save_entries(filename, entries)

    assert filename.exists()


def test_load_entries(tmp_path):
    """Test loading diary entries."""
    filename = tmp_path / "diary.json"
    entries = [
        {"entry_num": 1, "date": "12-10-2026",
         "time": "10:00 AM", "entry": "Went shopping."}
    ]

    save_entries(filename, entries)
    result = load_entries(filename)

    assert result == entries


def test_load_entries_missing_file(tmp_path):
    """Test loading a file that does not exist."""
    filename = tmp_path / "missing.json"

    result = load_entries(filename)

    assert result == []


def test_count_entries():
    """Test counting diary entries."""
    entries = [
        {"entry_num": 1, "date": "12-10-2026",
         "time": "10:00 AM", "entry": "Went shopping."},
        {"entry_num": 2, "date": "12-10-2026",
         "time": "11:00 AM", "entry": "Watched a movie."}
    ]

    assert count_entries(entries) == 2
    assert count_entries([]) == 0


def test_get_next_entry_num():
    """Test finding the next entry number."""
    entries = [
        {"entry_num": 1},
        {"entry_num": 2}
    ]

    assert get_next_entry_num(entries) == 3
    assert get_next_entry_num([]) == 1


def test_find_entries_by_date():
    """Test finding entries by date."""
    entries = [
        {"entry_num": 1, "date": "12-10-2026",
         "time": "10:00 AM", "entry": "Went shopping."},
        {"entry_num": 2, "date": "12-11-2026",
         "time": "11:00 AM", "entry": "Watched a movie."},
        {"entry_num": 3, "date": "12-10-2026",
         "time": "12:00 PM", "entry": "Went to class."}
    ]

    result = find_entries_by_date(entries, "12-10-2026")

    assert len(result) == 2
    assert result[0]["entry"] == "Went shopping."
    assert result[1]["entry"] == "Went to class."


def test_find_entries_by_keyword():
    """Test finding entries by keyword."""
    entries = [
        {"entry_num": 1, "date": "12-10-2026",
         "time": "10:00 AM", "entry": "Went shopping."},
        {"entry_num": 2, "date": "12-10-2026",
         "time": "11:00 AM", "entry": "Watched a movie."},
        {"entry_num": 3, "date": "12-11-2026",
         "time": "9:00 AM", "entry": "Shopping was fun."}
    ]

    result = find_entries_by_keyword(entries, "shopping")

    assert len(result) == 2
    assert result[0]["entry"] == "Went shopping."
    assert result[1]["entry"] == "Shopping was fun."


def test_count_entries_by_date():
    """Test counting entries by date."""
    entries = [
        {"entry_num": 1, "date": "12-10-2026"},
        {"entry_num": 2, "date": "12-10-2026"},
        {"entry_num": 3, "date": "12-11-2026"}
    ]

    assert count_entries_by_date(entries, "12-10-2026") == 2
    assert count_entries_by_date(entries, "12-11-2026") == 1
    assert count_entries_by_date(entries, "12-12-2026") == 0


def test_count_by_date():
    """Test counting entries for each date."""
    entries = [
        {"entry_num": 1, "date": "12-10-2026"},
        {"entry_num": 2, "date": "12-10-2026"},
        {"entry_num": 3, "date": "12-11-2026"}
    ]

    result = count_by_date(entries)

    assert result == {
        "12-10-2026": 2,
        "12-11-2026": 1
    }


def test_count_by_date_empty():
    """Test counting dates with no entries."""
    entries = []

    result = count_by_date(entries)

    assert result == {}
