# Assignment 2 Report
## Files, Exceptions and JSON

**Subject:** Advanced Programming (Python)  
**Instructor:** Tankeyev Samat  
**Student:** Yerbol Sartbayev  
**Topic:** CS2 Gaming Match Database

## Introduction
The purpose of this assignment is to practise reading and writing text files, processing records, handling expected exceptions, and saving structured data in JSON format. The project uses gaming match records with five fields: name, category, status, value (points), and code.

## Task 1 — Read the entire file
The program opens `records.txt` with UTF-8 encoding using a `with` statement and `read()`. It prints the complete file contents and removes trailing whitespace from the displayed text.

**Screenshot:** Insert a screenshot showing Task 1 code and output.

## Task 2 — Read line by line
The program iterates over the file using `for line in file` and numbers each record. Reading line by line is useful for large files because it avoids loading the entire file into memory.

**Screenshot:** Insert a screenshot showing Task 2 code and output.

## Task 3 — Keep data after closing the file
The program uses `readlines()` and then processes the stored lines outside the `with` block. Each nonempty line is split into five fields and converted into a dictionary. The numeric `value` field is converted to a float.

**Screenshot:** Insert a screenshot showing the resulting list of dictionaries.

## Task 4 — Search the file contents
The user enters a search term. The program strips surrounding spaces and compares text without case sensitivity. It displays all matching lines or a message when there are no matches. An empty search term is rejected.

**Screenshot:** Insert a screenshot showing a successful search and/or no-match result.

## Task 5 — Write a summary file
The program calculates the number of records, total points, smallest value, and largest value. It writes a readable report to `summary.txt` using write mode.

**Screenshot:** Insert a screenshot showing the code and `summary.txt` output.

## Task 6 — Append a new record
The program asks for the five fields and appends the new line to `records.txt` using append mode. It then reads the file again to show that previous records remain. Write mode (`w`) would erase the previous contents.

**Screenshot:** Insert a screenshot showing the appended record and file contents.

## Task 7 — Handle invalid numeric input
A loop and `try/except ValueError` validate the points field. Text input causes a helpful message and another prompt. Negative values are rejected, zero and positive values are accepted, and `q` cancels without appending a record.

**Screenshot:** Insert a screenshot testing text, a negative number, zero, a positive number, and cancellation.

## Task 8 — Handle division by zero
The average function uses `try`, `except ZeroDivisionError`, and `else`. It returns the average for a positive count and returns `None` when the count is zero.

**Screenshot:** Insert a screenshot showing both demonstrations.

## Task 9 — Process multiple files safely
The `show_file_summary(filename)` function catches `FileNotFoundError`. After a successful read, its `else` block displays the number of nonempty lines and approximate word count using `split()`.

**Screenshot:** Insert a screenshot showing both existing files and the missing file.

## Task 10 — Save and restore JSON data
The program saves the list of dictionaries using `json.dump()` and restores it using `json.load()`. It displays restored records, their count, and total points. JSON keeps structured data available after the program stops.

**Screenshot:** Insert a screenshot showing the restored records and `records.json`.

## Task 11 — Remember a returning user
The program attempts to load the name from `username.json`. If the file is missing, it asks for a nonempty name and saves it. On a later run, it displays a personalized welcome-back message.

**Screenshots:** Insert screenshots of the first run and returning-user run.

## Task 12 — Refactor your program
The final version is organized into functions for loading and saving JSON records, collecting a validated record, calculating summary information, and displaying the summary. Missing JSON data produces an empty list. The program allows the user to add a record or cancel and displays `No records available` when the list is empty.

**Screenshot:** Insert a screenshot showing the final program and summary output.

## Conclusion
This assignment demonstrates file input and output, line processing, dictionaries, searching, appending, exception handling, JSON persistence, and functional program organization. The project stores gaming match data and can restore and summarize it in later runs.

## GitHub
Repository link: [Insert your GitHub repository URL here]
