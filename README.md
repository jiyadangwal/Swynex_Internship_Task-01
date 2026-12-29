# Invoice CSV Parser

## Project Description
This project is a Python-based Invoice CSV Parser.
It reads invoice records from a CSV file, validates
the data and separates valid and invalid records.

## Features
- Reads invoice CSV files.
- Validates quantity, unit price and tax rate.
- Checks invoice date format.
- Saves valid records in output.csv.
- Stores errors in error_log.txt.

## Technologies Used
- Python
- CSV Module
- Datetime Module

## How to Run
1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the command:

   py parser.py

## Output Files
- output.csv
- error_log.txt

## Testing
Three test cases were performed:
- T01: Normal input
- T02: Missing quantity
- T03: Invalid quantity (0)