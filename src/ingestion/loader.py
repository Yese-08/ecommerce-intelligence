from pathlib import Path

import pandas as pd

from .config import DATASET_FILES, RAW_DATA_DIR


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


def load_datasets(
    raw_data_dir: Path = RAW_DATA_DIR,
) -> dict[str, pd.DataFrame]:
    """
    Carga todos los datasets definidos en DATASET_FILES.

    Esta función únicamente se encarga de la carga.
    No realiza validaciones de calidad, profiling
    ni generación de reportes.
    """

    datasets: dict[str, pd.DataFrame] = {}

    for dataset_name, file_name in DATASET_FILES.items():

        file_path = raw_data_dir / file_name

        _, dataframe = load_dataset(
            file_path=file_path,
            dataset_name=dataset_name,
        )

        datasets[dataset_name] = dataframe

    return datasets