
import pandas as pd
import numpy as np
import pytest

from missing_values import (
    examine_missing_values,
    calculate_standard_deviation,
    fill_missing_values
)


def test_empty_dataset():
    empty_data = pd.DataFrame()

    assert examine_missing_values(empty_data) is None
    assert calculate_standard_deviation(empty_data) is None
    assert fill_missing_values(empty_data) is None


def test_very_large_dataset(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    large_data = pd.DataFrame({
        "Book_ID": range(1, 100001),
        "Available_Copies": np.random.randint(1, 20, 100000),
        "Issued_Copies": np.random.randint(1, 10, 100000)
    })

    result = fill_missing_values(large_data)

    assert result is not None
    assert len(result[0]) == 100000
    assert len(result[1]) == 100000


def test_wrong_type_input():
    wrong_data = ["Python", "Data Science", "AI"]

    assert examine_missing_values(wrong_data) is None
    assert calculate_standard_deviation(wrong_data) is None
    assert fill_missing_values(wrong_data) is None


def test_missing_values_detection():
    data = pd.DataFrame({
        "Book_ID": [101, 102, 103],
        "Available_Copies": [5, np.nan, 4]
    })

    result = examine_missing_values(data)

    assert result["Available_Copies"] == 1


def test_standard_deviation():
    data = pd.DataFrame({
        "Book_ID": [101, 102, 103],
        "Available_Copies": [2, 4, 6]
    })

    result = calculate_standard_deviation(data)

    assert result is not None
    assert result["Available_Copies"] == pytest.approx(2.0)


def test_forward_and_backward_fill(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    data = pd.DataFrame({
        "Book_ID": [101, 102, 103],
        "Available_Copies": [5, np.nan, 4]
    })

    forward, backward = fill_missing_values(data)

    assert forward["Available_Copies"].isnull().sum() == 0
    assert backward["Available_Copies"].isnull().sum() == 0
    assert forward.loc[1, "Available_Copies"] == 5
    assert backward.loc[1, "Available_Copies"] == 4
