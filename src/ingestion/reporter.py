import json
from pathlib import Path


def save_json_report(
    report: dict,
    output_path: Path,
) -> None:
    """Guarda un reporte como JSON."""

    output_path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with output_path.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            report,
            file,
            indent=4,
            ensure_ascii=False,
        )
