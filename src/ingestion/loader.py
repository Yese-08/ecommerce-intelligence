from pathlib import Path

import pandas as pd


def load_csv(file_path: Path) -> pd.DataFrame:
    """Carga un archivo CSV en un DataFrame."""

    if not file_path.exists():
        raise FileNotFoundError(
            f"No existe el archivo: {file_path}"
        )

    if file_path.suffix.lower() != ".csv":
        raise ValueError(
            f"El archivo no es CSV: {file_path}"
        )

    return pd.read_csv(
        file_path,
        encoding="utf-8",
    )


def load_dataset(
    file_path: Path,
    dataset_name: str,
) -> tuple[str, pd.DataFrame]:
    """Carga un dataset y devuelve su nombre junto al DataFrame."""

    dataframe = load_csv(file_path)

    return dataset_name, dataframe
