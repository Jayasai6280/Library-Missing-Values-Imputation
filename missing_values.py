
import pandas as pd
import numpy as np
import logging
from pathlib import Path

# Configure error logging
logging.basicConfig(
    filename="imputation_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DATA_FILE = Path("library_data.csv")


def load_data(file_path=DATA_FILE):
    try:
        if not isinstance(file_path, (str, Path)):
            raise TypeError("File path must be a string or Path.")

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError("Library dataset not found.")

        data = pd.read_csv(path)

        if data.empty:
            raise ValueError("Dataset is empty.")

        if "Book_ID" not in data.columns:
            raise ValueError("Book_ID column is missing.")

        return data

    except Exception as error:
        logging.exception("Data loading error: %s", error)
        print("Error loading data:", error)
        return None


def examine_missing_values(data):
    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        if data.empty:
            raise ValueError("Dataset is empty.")

        print("\nMISSING VALUES")
        print(data.isnull().sum())

        return data.isnull().sum()

    except Exception as error:
        logging.exception("Missing value examination error: %s", error)
        print("Error:", error)
        return None


def calculate_standard_deviation(data):
    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        if data.empty:
            raise ValueError("Dataset is empty.")

        numeric_data = data.select_dtypes(include=np.number)

        if numeric_data.empty:
            raise ValueError("No numeric columns available.")

        result = numeric_data.std()

        print("\nSTANDARD DEVIATION")
        print(result)

        return result

    except Exception as error:
        logging.exception("Standard deviation error: %s", error)
        print("Error:", error)
        return None


def fill_missing_values(data):
    try:
        if not isinstance(data, pd.DataFrame):
            raise TypeError("Input must be a Pandas DataFrame.")

        if data.empty:
            raise ValueError("Dataset is empty.")

        forward_filled = data.ffill()
        backward_filled = data.bfill()

        forward_filled.to_csv("forward_filled_library.csv", index=False)
        backward_filled.to_csv("backward_filled_library.csv", index=False)

        print("\nForward fill completed.")
        print("Backward fill completed.")

        return forward_filled, backward_filled

    except Exception as error:
        logging.exception("Imputation error: %s", error)
        print("Error:", error)
        return None


def main():
    data = load_data()

    if data is None:
        return

    print("\nORIGINAL LIBRARY DATA")
    print(data)

    examine_missing_values(data)
    calculate_standard_deviation(data)
    fill_missing_values(data)

    print("\nLibrary missing value analysis completed.")


if __name__ == "__main__":
    main()
