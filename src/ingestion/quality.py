import pandas as pd


def check_duplicate_rows(
    dataframe: pd.DataFrame,
) -> int:
    """Cuenta filas completamente duplicadas."""

    return int(
        dataframe.duplicated().sum()
    )


def check_missing_values(
    dataframe: pd.DataFrame,
) -> dict[str, int]:
    """Cuenta valores nulos por columna."""

    return {
        column: int(value)
        for column, value in dataframe.isna().sum().items()
        if value > 0
    }


def check_negative_values(
    dataframe: pd.DataFrame,
) -> dict[str, int]:
    """Detecta valores negativos en columnas numéricas."""

    numeric_columns = dataframe.select_dtypes(
        include="number"
    )

    return {
        column: int(
            (numeric_columns[column] < 0).sum()
        )
        for column in numeric_columns.columns
        if (numeric_columns[column] < 0).any()
    }


def run_quality_checks(
    dataframe: pd.DataFrame,
) -> dict:
    """Ejecuta todos los controles de calidad básicos."""

    return {
        "duplicate_rows": check_duplicate_rows(
            dataframe
        ),

        "missing_values": check_missing_values(
            dataframe
        ),

        "negative_values": check_negative_values(
            dataframe
        ),
    }
