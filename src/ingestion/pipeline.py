from .config import (
    DATASET_FILES,
    RAW_DATA_DIR,
    REPORTS_DIR,
)
from .loader import load_csv
from .profiler import profile_dataframe
from .quality import run_quality_checks
from .reporter import save_json_report
from .validator import (
    validate_csv_structure,
    validate_raw_files,
)


def run_ingestion() -> dict:
    """Ejecuta el pipeline completo de ingesta."""

    print("=" * 60)
    print("ECOMMERCE INTELLIGENCE - DATA INGESTION")
    print("=" * 60)

    # --------------------------------------------------------
    # 1. Validar archivos
    # --------------------------------------------------------

    print("\n[1/4] Validando archivos...")

    file_paths = validate_raw_files(
        RAW_DATA_DIR
    )

    print(
        f"Archivos encontrados: {len(file_paths)}"
    )

    # --------------------------------------------------------
    # 2. Validar esquema y cargar
    # --------------------------------------------------------

    print("\n[2/4] Validando esquema y cargando datasets...")

    datasets = {}
    profiles = {}
    quality_results = {}

    for dataset_name, file_name in DATASET_FILES.items():

        file_path = RAW_DATA_DIR / file_name

        validate_csv_structure(
            file_path,
            dataset_name,
        )

        dataframe = load_csv(file_path)

        datasets[dataset_name] = dataframe

        profiles[dataset_name] = profile_dataframe(
            dataframe
        )

        quality_results[dataset_name] = run_quality_checks(
            dataframe
        )

        profile = profiles[dataset_name]

        print(f"\n{dataset_name}")
        print(f"  Filas: {profile['rows']:,}")
        print(f"  Columnas: {profile['columns']}")
        print(
            f"  Duplicados: "
            f"{profile['duplicate_rows']:,}"
        )

    # --------------------------------------------------------
    # 3. Generar reporte
    # --------------------------------------------------------

    print("\n[3/4] Generando reporte...")

    report = {
        "datasets": profiles,
        "quality": quality_results,
    }

    report_path = (
        REPORTS_DIR / "ingestion_report.json"
    )

    save_json_report(
        report,
        report_path,
    )

    print(
        f"Reporte generado: {report_path}"
    )

    # --------------------------------------------------------
    # 4. Resultado
    # --------------------------------------------------------

    print("\n[4/4] Ingesta completada.")
    print("=" * 60)

    return {
        "datasets": datasets,
        "profiles": profiles,
        "quality": quality_results,
    }


if __name__ == "__main__":
    run_ingestion()
