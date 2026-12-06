
# Library Missing Values Imputation

## Project Description
This project analyzes missing values in a Library Management System dataset and applies forward fill and backward fill techniques to handle missing data.

## Objectives
- Identify missing values in library records.
- Calculate standard deviation of numerical columns.
- Apply forward fill and backward fill techniques.
- Handle empty, large, and invalid inputs.
- Perform automated testing.

## Technologies Used
- Python
- Pandas
- NumPy
- Pytest

## Project Files
- library_data.csv - Original library dataset.
- missing_values.py - Main Python program.
- test_missing_values.py - Automated test cases.
- forward_filled_library.csv - Forward-filled dataset.
- backward_filled_library.csv - Backward-filled dataset.
- imputation_errors.log - Error log when errors occur.

## Design Choices
Pandas is used to process library records and identify missing values. NumPy supports numerical data processing. Standard deviation is calculated to understand the variation in numerical library data.

Forward fill uses the previous available value, while backward fill uses the next available value.

Input validation and exception handling are included to manage invalid inputs. Logging records errors for troubleshooting.

## Edge Case Testing
The automated tests cover:
1. Empty dataset.
2. Very large dataset containing 100,000 records.
3. Wrong-type input.
4. Missing value detection.
5. Standard deviation calculation.
6. Forward and backward fill operations.

## How to Run
Run the main program:

    python missing_values.py

Run automated tests:

    python -m pytest -v

## Expected Outcome
The project identifies missing library data, calculates standard deviation, generates forward-filled and backward-filled CSV files, and tests important edge cases.
