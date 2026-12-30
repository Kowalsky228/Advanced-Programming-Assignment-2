"""
Assignment 2 - Files, Exceptions and JSON
Subject: Advanced Programming (Python)
Student: Yerbol Sartbayev
Instructor: Tankeyev Samat
Topic: CS2 Gaming Match Database
"""

import json
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
RECORDS_FILE = BASE_DIR / "records.txt"
SUMMARY_FILE = BASE_DIR / "summary.txt"
JSON_FILE = BASE_DIR / "records.json"
USERNAME_FILE = BASE_DIR / "username.json"


def task1_read_entire_file():
    """Read and display the complete records file."""
    print("\n--- TASK 1: READ THE ENTIRE FILE ---")

    with open(RECORDS_FILE, "r", encoding="utf-8") as file:
        content = file.read()
    print("CS2 GAMING MATCH DATABASE")
    print(content.rstrip())


def task2_read_line_by_line():
    """Read records one line at a time and number them."""
    print("\n--- TASK 2: READ LINE BY LINE ---")
    with open(RECORDS_FILE, "r", encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            print(f"{number}. {line.rstrip()}")
    print("This approach is useful for large files because it processes one line at a time instead of loading the entire file into memory.")


def task3_build_record_dictionaries():
    """Read lines and convert them into a list of dictionaries."""
    print("\n--- TASK 3: BUILD RECORD DICTIONARIES ---")
    with open(RECORDS_FILE, "r", encoding="utf-8") as file:
        lines = file.readlines()

    records = []
    for line in lines:
        line = line.strip()
        if not line:
            continue
        name, category, status, value, code = line.split(";")
        records.append({
            "name": name,
            "category": category,
            "status": status,
            "value": float(value),
            "code": code
        })

    print(records)
    return records


def task4_search_file():
    """Search records without case-sensitive matching."""
    print("\n--- TASK 4: SEARCH THE FILE ---")
    search_term = input("Enter a player name or category to search: ").strip()

    if not search_term:
        print("Search term cannot be empty.")
        return

    matches = []
    with open(RECORDS_FILE, "r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()
            if search_term.casefold() in clean_line.casefold():
                matches.append(clean_line)

    if matches:
        for match in matches:
            print(match)
    else:
        print("No matching records")


def task5_write_summary(records):
    """Calculate statistics and write them to summary.txt."""
    print("\n--- TASK 5: WRITE A SUMMARY FILE ---")
    values = [record["value"] for record in records]
    report = (
        "CS2 Gaming Match Summary\n"
        "Numeric unit: points\n"
        f"Number of records: {len(records)}\n"
        f"Total points: {sum(values):.2f}\n"
        f"Smallest value: {min(values):.2f} points\n"
        f"Largest value: {max(values):.2f} points\n"
    )

    with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
        file.write(report)

    print(report)


def task6_append_record():
    """Collect a correctly formatted record and append it to records.txt."""
    print("\n--- TASK 6: APPEND A NEW RECORD ---")
    print("Enter one additional record.")
    name = input("Player name: ").strip()
    category = input("Category: ").strip()
    status = input("Status: ").strip()
    value = input("Points (number): ").strip()
    code = input("Code: ").strip()

    new_line = f"{name};{category};{status};{value};{code}\n"
    with open(RECORDS_FILE, "a", encoding="utf-8") as file:
        file.write(new_line)

    with open(RECORDS_FILE, "r", encoding="utf-8") as file:
        print("\nFile contents after appending:")
        print(file.read().rstrip())

    print('If mode "w" were used, the old file contents would be erased and replaced.')


def collect_valid_number():
    """Ask for a non-negative number, or return None when cancelled."""
    while True:
        raw_value = input("Enter points (zero or positive number, or q to cancel): ").strip()

        if raw_value.casefold() == "q":
            return None

        try:
            value = float(raw_value)
            if value < 0:
                print("Negative numbers are not allowed. Try again.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a number, such as 12 or 12.5.")


def task7_validate_and_append():
    """Validate numeric input and append a record only when not cancelled."""
    print("\n--- TASK 7: HANDLE INVALID NUMERIC INPUT ---")
    name = input("Player name: ").strip()
    category = input("Category: ").strip()
    status = input("Status: ").strip()
    value = collect_valid_number()

    if value is None:
        print("Operation cancelled. No record was appended.")
        return

    code = input("Code: ").strip()
    with open(RECORDS_FILE, "a", encoding="utf-8") as file:
        file.write(f"{name};{category};{status};{value:g};{code}\n")
    print("Record successfully appended.")


def calculate_average(total, record_count):
    """Return the average, or None when the record count is zero."""
    try:
        average = total / record_count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return average


def task8_division_by_zero():
    """Demonstrate average calculation with positive and zero counts."""
    print("\n--- TASK 8: HANDLE DIVISION BY ZERO ---")
    print(f"Average with 4 records: {calculate_average(80, 4)}")
    print(f"Average with 0 records: {calculate_average(80, 0)}")


def show_file_summary(filename):
    """Display nonempty line count and approximate word count for a file."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            content = file.read()
    except FileNotFoundError:
        print(f"File not found: {filename}")
    else:
        lines = [line for line in content.splitlines() if line.strip()]
        word_count = len(content.split())
        print(f"{filename}: {len(lines)} nonempty lines, approximately {word_count} words")


def task9_process_multiple_files():
    """Safely process two existing files and one missing file."""
    print("\n--- TASK 9: PROCESS MULTIPLE FILES SAFELY ---")
    show_file_summary(RECORDS_FILE)
    show_file_summary(BASE_DIR / "gaming_notes.txt")
    show_file_summary(BASE_DIR / "missing_file.txt")


def save_records_to_json(records):
    """Save record dictionaries to a JSON file."""
    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


def load_records_from_json():
    """Load record dictionaries from the JSON file."""
    with open(JSON_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def task10_save_and_restore_json(records):
    """Save records as JSON, restore them, and display basic statistics."""
    print("\n--- TASK 10: SAVE AND RESTORE JSON DATA ---")
    save_records_to_json(records)
    restored_records = load_records_from_json()
    print("Restored records:")
    print(restored_records)
    print(f"Number of restored records: {len(restored_records)}")
    total = sum(record["value"] for record in restored_records)
    print(f"Total points: {total:g}")
    return restored_records


def task11_remember_user():
    """Load a returning user's name or ask for and save a new name."""
    print("\n--- TASK 11: REMEMBER A RETURNING USER ---")
    try:
        with open(USERNAME_FILE, "r", encoding="utf-8") as file:
            username_data = json.load(file)
        username = username_data["name"]
        print(f"Welcome back, {username}!")
    except FileNotFoundError:
        while True:
            username = input("Welcome! Enter your name: ").strip()
            if username:
                break
            print("Name cannot be empty.")
        with open(USERNAME_FILE, "w", encoding="utf-8") as file:
            json.dump({"name": username}, file, indent=4)
        print(f"Nice to meet you, {username}! Your name has been saved.")


def load_record_dictionaries():
    """Load saved records from JSON, returning an empty list if missing."""
    try:
        with open(JSON_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_record_dictionaries(records):
    """Save all record dictionaries to JSON."""
    with open(JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


def collect_new_record():
    """Collect a new record and validate its numeric value."""
    print("\nEnter a new gaming record. Enter q as the player name to cancel.")
    name = input("Player name: ").strip()
    if name.casefold() == "q":
        return None

    category = input("Category: ").strip()
    status = input("Status: ").strip()
    value = collect_valid_number()
    if value is None:
        return None

    code = input("Code: ").strip()
    return {
        "name": name,
        "category": category,
        "status": status,
        "value": value,
        "code": code
    }


def calculate_summary(records):
    """Calculate count, total, average, minimum, and maximum values."""
    if not records:
        return None

    values = [record["value"] for record in records]
    return {
        "count": len(records),
        "total": sum(values),
        "average": sum(values) / len(values),
        "minimum": min(values),
        "maximum": max(values)
    }


def display_summary(summary):
    """Display summary statistics or a message when no records exist."""
    print("\n--- GAMING DATABASE SUMMARY ---")
    if summary is None:
        print("No records available")
        return

    print(f"Number of records: {summary['count']}")
    print(f"Total points: {summary['total']:g}")
    print(f"Average points: {summary['average']:.2f}")
    print(f"Minimum points: {summary['minimum']:g}")
    print(f"Maximum points: {summary['maximum']:g}")


def task12_refactored_program():
    """Run the final refactored program using JSON storage."""
    print("\n--- TASK 12: REFACTORED GAMING PROGRAM ---")
    records = load_record_dictionaries()

    print(f"Loaded {len(records)} saved record(s).")
    choice = input("Would you like to add a record? (y/n): ").strip().casefold()

    if choice == "y":
        new_record = collect_new_record()
        if new_record is not None:
            records.append(new_record)
            save_record_dictionaries(records)
            print("New record saved.")
        else:
            print("No record added.")
    else:
        print("No new record added.")

    summary = calculate_summary(records)
    display_summary(summary)


def main():
    """Run Tasks 1-12 in order."""
    task1_read_entire_file()
    task2_read_line_by_line()
    records = task3_build_record_dictionaries()
    task4_search_file()
    task5_write_summary(records)
    task6_append_record()
    task7_validate_and_append()
    task8_division_by_zero()
    task9_process_multiple_files()
    restored_records = task10_save_and_restore_json(records)
    task11_remember_user()
    task12_refactored_program()


if __name__ == "__main__":
    main()
