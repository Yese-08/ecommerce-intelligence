from pathlib import Path

import pandas as pd

from .config import DATASET_FILES, DATASET_SCHEMAS


def validate_raw_files(raw_data_dir: Path) -> list[Path]:
    """Valida que todos los archivos requeridos existan."""

    missing_files = []
    available_files = []

    for file_name in DATASET_FILES.values():
        file_path = raw_data_dir / file_name

        if not file_path.is_file():
            missing_files.append(file_name)
            continue

        available_files.append(file_path)

    if missing_files:
        missing = "\n".join(
            f"  - {file_name}"
            for file_name in missing_files
        )

        raise FileNotFoundError(
            f"Faltan archivos requeridos:\n{missing}"
        )

    return available_files


def validate_csv_structure(
    file_path: Path,
    dataset_name: str,
) -> None:
    """Valida que un CSV tenga las columnas esperadas."""

    if file_path.stat().st_size == 0:
        raise ValueError(
            f"El archivo está vacío: {file_path.name}"
        )

    expected_columns = DATASET_SCHEMAS[dataset_name]

    actual_columns = list(
        pd.read_csv(file_path, nrows=0).columns
    )

    missing_columns = set(expected_columns) - set(actual_columns)
    unexpected_columns = set(actual_columns) - set(expected_columns)

    if missing_columns:
        raise ValueError(
            f"{dataset_name}: faltan columnas: "
            f"{sorted(missing_columns)}"
        )

    if unexpected_columns:
        raise ValueError(
            f"{dataset_name}: columnas no esperadas: "
            f"{sorted(unexpected_columns)}"
        )
