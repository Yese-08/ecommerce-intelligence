import pandas as pd
import pytest

from src.ingestion.config import DATASET_FILES, RAW_DATA_DIR
from src.ingestion.loader import load_csv
from src.ingestion.profiler import profile_dataframe
from src.ingestion.validator import validate_raw_files


def test_validate_raw_files():
    files = validate_raw_files(RAW_DATA_DIR)

    assert len(files) == len(DATASET_FILES)


def test_load_csv():
    file_path = RAW_DATA_DIR / DATASET_FILES["orders"]

    dataframe = load_csv(file_path)

    assert isinstance(dataframe, pd.DataFrame)
    assert not dataframe.empty


def test_profile_dataframe():
    dataframe = pd.DataFrame(
        {
            "id": [1, 2, 3],
            "value": [10.0, None, 30.0],
        }
    )

    profile = profile_dataframe(dataframe)

    assert profile["rows"] == 3
    assert profile["columns"] == 2
    assert profile["missing_values"]["value"] == 1
    assert profile["duplicate_rows"] == 0


def test_expected_dataset_files():
    files = validate_raw_files(RAW_DATA_DIR)

    file_names = {file.name for file in files}

    assert file_names == set(DATASET_FILES.values())
