4
"""Main program for the diary project."""

from datetime import datetime
from diary2 import (
    add_entry,
    count_by_date,
    count_entries,
    count_entries_by_date,
    find_entries_by_date,
    find_entries_by_keyword,
    get_next_entry_num,
    load_entries,
    save_entries,
)


def write_entry(entries, entry_num, date):
    """Ask the user to write a diary entry."""
    entry = input("Write your diary entry: ")
    time = datetime.now().strftime("%m-%d-%Y %I:%M %p")

    add_entry(entries, entry_num, date, time, entry)

    print("Your diary entry has been saved!")


def display_entries(entries):
    """Display diary entries."""
    if len(entries) == 0:
        print("No diary entries found.")

    else:
        for entry in entries:
            print(f"\nEntry #{entry['entry_num']}")
            print(f"Date: {entry['date']}")
            print(f"Time: {entry['time']}")
            print(f"Entry: {entry['entry']}")


def search_menu(entries):
    """Let the user search diary entries."""
    while True:
        print("\n--- Search Diary ---")
        print("1. Search by date")
        print("2. Search by word")
        print("0. Return")

        choice = input("Choose an option: ")

        if choice == "1":
            date = input("Enter the date: ")
            results = find_entries_by_date(entries, date)
            display_entries(results)

        elif choice == "2":
            keyword = input("Enter a word: ")
            results = find_entries_by_keyword(entries, keyword)
            display_entries(results)

        elif choice == "0":
            break

        else:
            print("Invalid choice.")


def main():
    """Run the diary program."""
    filename = "diary_entries.json"
    entries = load_entries(filename)

    print("--- Welcome to your Diary ---")

    while True:
        print("\n1. Add a diary entry")
        print("2. View all entries")
        print("3. Search entries")
        print("4. Count entries by date")
        print("5. Show entry counts by date")
        print("0. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            date = input("Enter the date: ")
            entry_num = get_next_entry_num(entries)

            write_entry(entries, entry_num, date)
            save_entries(filename, entries)

        elif choice == "2":
            display_entries(entries)

        elif choice == "3":
            search_menu(entries)

        elif choice == "4":
            date = input("Enter the date: ")
            total = count_entries_by_date(entries, date)
            print(f"You wrote {total} entries on {date}.")

        elif choice == "5":
            date_counts = count_by_date(entries)

            for date, total in date_counts.items():
                print(f"{date}: {total} entries")

        elif choice == "0":
            print(f"Total diary entries: {count_entries(entries)}")
            print("Thank you for using your diary!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
