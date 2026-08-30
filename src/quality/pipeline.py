from src.ingestion.loader import load_datasets

from .checks import run_all_checks


def print_quality_summary(
    results: dict,
) -> None:
    """
    Imprime un resumen de los controles de calidad.
    """

    print("\n" + "=" * 60)
    print("ECOMMERCE INTELLIGENCE - DATA QUALITY")
    print("=" * 60)

    total_checks = 0
    passed_checks = 0
    failed_checks = 0

    for category, checks in results.items():

        print(f"\n[{category.upper()}]")

        for name, result in checks.items():

            total_checks += 1

            passed = result.get(
                "passed",
                False,
            )

            if passed:
                passed_checks += 1
                status = "PASS"
            else:
                failed_checks += 1
                status = "FAIL"

            print(
                f"  {status} | {name}"
            )

    print("\n" + "-" * 60)

    print(
        f"Controles ejecutados: {total_checks}"
    )

    print(
        f"Controles aprobados:  {passed_checks}"
    )

    print(
        f"Controles fallidos:   {failed_checks}"
    )

    print("-" * 60)


def run_quality() -> dict:
    """
    Ejecuta el pipeline completo de calidad de datos.
    """

    print("=" * 60)
    print("ECOMMERCE INTELLIGENCE - DATA QUALITY")
    print("=" * 60)

    # --------------------------------------------------------
    # 1. Cargar datasets
    # --------------------------------------------------------

    print("\n[1/2] Cargando datasets...")

    datasets = load_datasets()

    print(
        f"Datasets cargados: {len(datasets)}"
    )

    # --------------------------------------------------------
    # 2. Ejecutar controles
    # --------------------------------------------------------

    print(
        "\n[2/2] Ejecutando controles de calidad..."
    )

    results = run_all_checks(
        datasets
    )

    print_quality_summary(
        results
    )

    print("\nProceso de calidad completado.")

    return results


if __name__ == "__main__":
    run_quality()
    