import pandas as pd


def profile_dataframe(dataframe: pd.DataFrame) -> dict:
    """Genera un perfil técnico del DataFrame."""

    rows = len(dataframe)

    missing_values = dataframe.isna().sum()

    numeric_columns = dataframe.select_dtypes(
        include="number"
    )

    numeric_summary = {}

    if not numeric_columns.empty:
        numeric_summary = (
            numeric_columns
            .describe()
            .to_dict()
        )

    return {
        "rows": rows,

        "columns": len(dataframe.columns),

        "column_names": list(dataframe.columns),

        "dtypes": {
            column: str(dtype)
            for column, dtype in dataframe.dtypes.items()
        },

        "missing_values": {
            column: int(value)
            for column, value in missing_values.items()
        },

        "missing_percentage": {
            column: round(
                (value / rows) * 100,
                2,
            ) if rows else 0.0
            for column, value in missing_values.items()
        },

        "unique_values": {
            column: int(
                dataframe[column].nunique(
                    dropna=True
                )
            )
            for column in dataframe.columns
        },

        "duplicate_rows": int(
            dataframe.duplicated().sum()
        ),

        "memory_usage_mb": round(
            dataframe.memory_usage(
                deep=True
            ).sum() / 1024**2,
            2,
        ),

        "numeric_summary": numeric_summary,
    }
