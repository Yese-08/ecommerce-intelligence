import pandas as pd
import pytest

from src.quality.rules import (
    validate_date_order,
    validate_foreign_key,
    validate_non_negative,
    validate_not_null,
    validate_numeric_range,
    validate_unique,
)


def test_numeric_range_passes():

    dataframe = pd.DataFrame({
        "score": [1, 3, 5],
    })

    result = validate_numeric_range(
        dataframe,
        "score",
        minimum=1,
        maximum=5,
    )

    assert result["passed"] is True
    assert result["invalid_rows"] == 0


def test_numeric_range_detects_invalid_values():

    dataframe = pd.DataFrame({
        "score": [1, 3, 6],
    })

    result = validate_numeric_range(
        dataframe,
        "score",
        minimum=1,
        maximum=5,
    )

    assert result["passed"] is False
    assert result["invalid_rows"] == 1


def test_non_negative_detects_negative_values():

    dataframe = pd.DataFrame({
        "price": [10, 20, -5],
    })

    result = validate_non_negative(
        dataframe,
        "price",
    )

    assert result["passed"] is False
    assert result["invalid_rows"] == 1


def test_not_null_detects_missing_values():

    dataframe = pd.DataFrame({
        "id": [1, None, 3],
    })

    result = validate_not_null(
        dataframe,
        "id",
    )

    assert result["passed"] is False
    assert result["null_rows"] == 1


def test_unique_detects_duplicates():

    dataframe = pd.DataFrame({
        "id": [1, 2, 2, 3],
    })

    result = validate_unique(
        dataframe,
        "id",
    )

    assert result["passed"] is False
    assert result["duplicate_rows"] == 1


def test_foreign_key_passes():

    parent = pd.DataFrame({
        "id": ["A", "B", "C"],
    })

    child = pd.DataFrame({
        "parent_id": ["A", "B", "C"],
    })

    result = validate_foreign_key(
        child,
        "parent_id",
        parent,
        "id",
    )

    assert result["passed"] is True
    assert result["orphan_rows"] == 0


def test_foreign_key_detects_orphans():

    parent = pd.DataFrame({
        "id": ["A", "B"],
    })

    child = pd.DataFrame({
        "parent_id": ["A", "B", "X"],
    })

    result = validate_foreign_key(
        child,
        "parent_id",
        parent,
        "id",
    )

    assert result["passed"] is False
    assert result["orphan_rows"] == 1


def test_date_order_passes():

    dataframe = pd.DataFrame({
        "start": [
            "2026-01-01",
            "2026-01-02",
        ],
        "end": [
            "2026-01-03",
            "2026-01-04",
        ],
    })

    result = validate_date_order(
        dataframe,
        "start",
        "end",
    )

    assert result["passed"] is True


def test_date_order_detects_invalid_values():

    dataframe = pd.DataFrame({
        "start": [
            "2026-01-05",
        ],
        "end": [
            "2026-01-03",
        ],
    })

    result = validate_date_order(
        dataframe,
        "start",
        "end",
    )

    assert result["passed"] is False
    assert result["invalid_rows"] == 1