import pandas as pd


def validate_numeric_range(
    dataframe: pd.DataFrame,
    column: str,
    minimum: float | None = None,
    maximum: float | None = None,
) -> dict:
    """
    Valida que los valores numéricos de una columna
    estén dentro de un rango permitido.
    """

    if column not in dataframe.columns:
        raise KeyError(
            f"La columna '{column}' no existe."
        )

    series = dataframe[column]

    invalid_mask = pd.Series(
        False,
        index=dataframe.index,
    )

    if minimum is not None:
        invalid_mask |= series < minimum

    if maximum is not None:
        invalid_mask |= series > maximum

    invalid_rows = int(
        invalid_mask.sum()
    )

    return {
        "column": column,
        "minimum": minimum,
        "maximum": maximum,
        "invalid_rows": invalid_rows,
        "passed": invalid_rows == 0,
    }


def validate_non_negative(
    dataframe: pd.DataFrame,
    column: str,
) -> dict:
    """
    Valida que una columna numérica
    no contenga valores negativos.
    """

    return validate_numeric_range(
        dataframe=dataframe,
        column=column,
        minimum=0,
    )


def validate_not_null(
    dataframe: pd.DataFrame,
    column: str,
) -> dict:
    """
    Valida que una columna no contenga
    valores nulos.
    """

    if column not in dataframe.columns:
        raise KeyError(
            f"La columna '{column}' no existe."
        )

    null_count = int(
        dataframe[column].isna().sum()
    )

    return {
        "column": column,
        "null_rows": null_count,
        "passed": null_count == 0,
    }


def validate_unique(
    dataframe: pd.DataFrame,
    column: str,
) -> dict:
    """
    Valida que los valores no nulos de una columna
    sean únicos.
    """

    if column not in dataframe.columns:
        raise KeyError(
            f"La columna '{column}' no existe."
        )

    duplicate_count = int(
        dataframe[column].duplicated().sum()
    )

    return {
        "column": column,
        "duplicate_rows": duplicate_count,
        "passed": duplicate_count == 0,
    }


def validate_foreign_key(
    child_dataframe: pd.DataFrame,
    child_column: str,
    parent_dataframe: pd.DataFrame,
    parent_column: str,
) -> dict:
    """
    Valida integridad referencial entre dos DataFrames.

    Detecta valores presentes en la tabla hija
    que no existen en la tabla padre.
    """

    if child_column not in child_dataframe.columns:
        raise KeyError(
            f"La columna hija '{child_column}' no existe."
        )

    if parent_column not in parent_dataframe.columns:
        raise KeyError(
            f"La columna padre '{parent_column}' no existe."
        )

    parent_values = set(
        parent_dataframe[parent_column]
        .dropna()
        .unique()
    )

    orphan_mask = (
        ~child_dataframe[child_column].isin(parent_values)
        & child_dataframe[child_column].notna()
    )

    orphan_rows = int(
        orphan_mask.sum()
    )

    return {
        "child_column": child_column,
        "parent_column": parent_column,
        "orphan_rows": orphan_rows,
        "passed": orphan_rows == 0,
    }


def validate_date_order(
    dataframe: pd.DataFrame,
    start_column: str,
    end_column: str,
) -> dict:
    """
    Valida que una fecha de inicio no sea posterior
    a una fecha de finalización.
    """

    if start_column not in dataframe.columns:
        raise KeyError(
            f"La columna '{start_column}' no existe."
        )

    if end_column not in dataframe.columns:
        raise KeyError(
            f"La columna '{end_column}' no existe."
        )

    start_dates = pd.to_datetime(
        dataframe[start_column],
        errors="coerce",
    )

    end_dates = pd.to_datetime(
        dataframe[end_column],
        errors="coerce",
    )

    invalid_mask = (
        start_dates.notna()
        & end_dates.notna()
        & (start_dates > end_dates)
    )

    invalid_rows = int(
        invalid_mask.sum()
    )

    return {
        "start_column": start_column,
        "end_column": end_column,
        "invalid_rows": invalid_rows,
        "passed": invalid_rows == 0,
    }