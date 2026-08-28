# Ecommerce Intelligence — Progress Log

Registro cronológico de las sesiones de desarrollo del proyecto.

Este documento registra el avance técnico realizado durante cada sesión de trabajo, las decisiones adoptadas, los artefactos generados, las validaciones ejecutadas y el estado en que queda el proyecto al finalizar cada jornada.

---

# Sesión 01 — Definición del proyecto

**Fecha:** 26 de agosto de 2026

**Fase:** Project Definition

**Rama de trabajo:** `feature/*`

## Objetivo de la sesión

Establecer la dirección técnica y funcional del proyecto antes de comenzar la implementación.

## Trabajo realizado

Se definió el proyecto **Ecommerce Intelligence** como una solución de análisis de datos orientada a transformar datos transaccionales de comercio electrónico en información útil para la toma de decisiones comerciales.

Se establecieron:

* Objetivo general del proyecto.
* Preguntas de negocio.
* Indicadores iniciales.
* Tecnologías previstas.
* Alcance inicial.
* Resultado esperado.
* Estrategia de control de versiones.

## Preguntas de negocio definidas

* ¿Cómo evolucionan las ventas a través del tiempo?
* ¿Qué productos generan mayor facturación?
* ¿Qué categorías presentan mejor rendimiento?
* ¿Cuál es el ticket promedio?
* ¿Qué clientes presentan mayor valor?
* ¿Existe comportamiento estacional?
* ¿Qué patrones de compra pueden identificarse?
* ¿Qué oportunidades de negocio pueden derivarse del análisis?

## Indicadores iniciales

* Revenue.
* Number of Orders.
* Average Order Value.
* Units Sold.
* Unique Customers.
* Repeat Customer Rate.
* Revenue per Customer.

## Estrategia Git definida

Se estableció una estrategia basada en:

```text
main
  │
  └── develop
        │
        └── feature/*
```

`main` representa versiones estables.

`develop` representa la rama de integración.

Las funcionalidades se desarrollan en ramas `feature/*`.

## Decisión de integración

Durante esta etapa se estableció que **no se realizarán merges prematuros hacia `main`**.

El código se desarrollará y validará mediante ramas de funcionalidad. La integración hacia `main` se realizará únicamente cuando exista una primera versión funcional y estable del proyecto.

## Estado al finalizar la sesión

**Completado:** definición funcional y técnica inicial.

**Siguiente objetivo:** selección y documentación de la fuente de datos.

---

# Sesión 02 — Selección y documentación de datos

**Fecha:** 27 de agosto de 2026

**Fase:** Data Source Definition

## Objetivo de la sesión

Seleccionar una fuente de datos pública que permitiera desarrollar las preguntas de negocio y los indicadores definidos durante la primera sesión.

## Dataset seleccionado

**Brazilian E-Commerce Public Dataset by Olist**

Proveedor: Olist.

Plataforma de distribución: Kaggle.

El dataset fue seleccionado por proporcionar información relacionada con:

* Clientes.
* Pedidos.
* Productos.
* Líneas de pedido.
* Vendedores.
* Pagos.
* Reseñas.
* Geolocalización.
* Categorías.

## Documentación generada

Se creó y estructuró:

```text
docs/data-source.md
```

El documento registra:

* Fuente.
* Dataset.
* Origen.
* Descripción.
* Período.
* Granularidad.
* Archivos.
* Entidades.
* Objetivos analíticos.
* Indicadores.
* Criterios de calidad.
* Limitaciones.
* Estrategia de almacenamiento.
* Reproducibilidad.
* Estado de aprobación de la fuente.

## Decisión técnica

Los archivos originales se mantendrán en:

```text
data/raw/
```

Los datos originales no forman parte del código fuente de Git.

La futura información transformada se ubicará en:

```text
data/processed/
```

## Estado al finalizar la sesión

**Completado:** fuente de datos seleccionada y documentada.

**Siguiente objetivo:** implementar la ingesta reproducible del dataset.

---

# Sesión 03 — Data Ingestion

**Fecha:** 28 de agosto de 2026

**Fase:** Data Ingestion & Initial Profiling

**Rama:** `feature/data-ingestion`

## Objetivo de la sesión

Implementar la primera etapa de procesamiento técnico de los datos: validación de archivos, carga, profiling inicial y pruebas automatizadas.

## Datos incorporados

Se incorporaron los nueve archivos originales del dataset Olist en:

```text
data/raw/
```

Archivos:

```text
olist_customers_dataset.csv
olist_geolocation_dataset.csv
olist_orders_dataset.csv
olist_order_items_dataset.csv
olist_order_payments_dataset.csv
olist_order_reviews_dataset.csv
olist_products_dataset.csv
olist_sellers_dataset.csv
product_category_name_translation.csv
```

## Módulo de ingesta

Se creó:

```text
src/ingestion/
```

con la siguiente estructura:

```text
src/
└── ingestion/
    ├── __init__.py
    ├── config.py
    ├── loader.py
    ├── validator.py
    ├── profiler.py
    └── pipeline.py
```

## Responsabilidades

### `config.py`

Centraliza:

* Raíz del proyecto.
* Directorio de datos.
* Directorio `raw`.
* Directorio `processed`.
* Archivos esperados del dataset.

### `loader.py`

Implementa la carga controlada de archivos CSV mediante:

```python
load_csv()
```

La función valida existencia y extensión antes de cargar el archivo.

### `validator.py`

Implementa:

```python
validate_raw_files()
```

Esta función comprueba que todos los archivos definidos en la configuración estén presentes antes de ejecutar la ingesta.

### `profiler.py`

Implementa:

```python
profile_dataframe()
```

El profiling obtiene:

* Filas.
* Columnas.
* Nombres de columnas.
* Tipos de datos.
* Valores nulos.
* Porcentaje de nulos.
* Cardinalidad.
* Duplicados.
* Uso de memoria.
* Estadísticas numéricas.

Durante el desarrollo se detectó y corrigió un error provocado por datasets sin columnas numéricas al utilizar `DataFrame.describe()`.

### `pipeline.py`

Orquesta el proceso completo:

```text
Validación
    ↓
Carga
    ↓
Profiling
    ↓
Quality checks
    ↓
Reporte
```

## Resultado de la ingesta

Los nueve datasets fueron cargados correctamente.

| Dataset              |     Filas | Columnas | Duplicados |
| -------------------- | --------: | -------: | ---------: |
| customers            |    99,441 |        5 |          0 |
| geolocation          | 1,000,163 |        5 |    261,831 |
| orders               |    99,441 |        8 |          0 |
| order_items          |   112,650 |        7 |          0 |
| order_payments       |   103,886 |        5 |          0 |
| order_reviews        |    99,224 |        7 |          0 |
| products             |    32,951 |        9 |          0 |
| sellers              |     3,095 |        4 |          0 |
| category_translation |        71 |        2 |          0 |

## Hallazgos iniciales

El profiling permitió identificar:

* Duplicados en `geolocation`.
* Valores faltantes en determinadas fechas de `orders`.
* Valores faltantes en atributos de `products`.
* Alta presencia de valores faltantes en comentarios de `order_reviews`.
* Valores negativos en coordenadas geográficas.

Se determinó que los valores negativos de latitud y longitud **no pueden clasificarse automáticamente como errores**, debido a que pueden representar coordenadas válidas del hemisferio sur y oeste.

Esto establece una consideración importante para la siguiente fase: las reglas de calidad deberán ser **específicas por dominio y variable**, no únicamente reglas genéricas.

## Reporte generado

Se implementó la generación automática de:

```text
reports/ingestion_report.json
```

Este reporte contiene información del profiling y de las validaciones iniciales.

## Pruebas automatizadas

Se trasladaron las pruebas a:

```text
tests/
└── ingestion/
    └── test_ingestion.py
```

Resultado:

```text
4 passed
```

Pruebas ejecutadas:

```text
test_validate_raw_files
test_load_csv
test_profile_dataframe
test_expected_dataset_files
```

Comando:

```powershell
python -m pytest tests\ingestion -v
```

## Validación de compilación

Se ejecutó:

```powershell
python -m compileall src
```

Resultado:

```text
Sin errores de compilación.
```

## Validación del pipeline

Se ejecutó:

```powershell
python -m src.ingestion.pipeline
```

Resultado:

```text
Validación de archivos: OK
Datasets cargados: 9
Profiling: OK
Reporte generado: OK
Pipeline: OK
```

## Estado al finalizar la sesión

**Completado:**

* Ingesta inicial.
* Validación de archivos.
* Carga de datasets.
* Profiling.
* Quality checks iniciales.
* Reporte automático.
* Pruebas automatizadas.
* Validación de compilación.

**Estado de la rama:**

```text
feature/data-ingestion
```

**No se ha realizado merge a `main`.**

---

# Estado general del proyecto

Al finalizar la tercera sesión, el proyecto se encuentra en:

```text
PROJECT DEFINITION
        ↓
DATA SOURCE
        ↓
DATA INGESTION
        ↓
INITIAL PROFILING
        ↓
[ ACTUAL ]
        ↓
DATA QUALITY & TRANSFORMATION
        ↓
PROCESSED DATA
        ↓
EDA
        ↓
BUSINESS ANALYSIS
        ↓
STATISTICAL ANALYSIS
        ↓
SEGMENTATION / MODELING
        ↓
VISUALIZATION
        ↓
BUSINESS INSIGHTS
        ↓
INITIAL FUNCTIONAL VERSION
```

## Próxima sesión

La siguiente etapa será **Data Quality & Transformation**.

El objetivo será pasar de conocer la estructura de los datos a establecer reglas formales para determinar:

* Qué datos son válidos.
* Qué datos deben corregirse.
* Qué valores faltantes son aceptables.
* Qué duplicados son legítimos.
* Qué relaciones entre tablas deben cumplirse.
* Qué transformaciones deben realizarse.
* Qué datos podrán pasar a `data/processed/`.

Esta etapa deberá completarse antes de iniciar el análisis exploratorio de negocio.

---

# Regla de control del proyecto

Cada sesión deberá cerrar registrando:

1. Objetivo.
2. Trabajo realizado.
3. Decisiones técnicas.
4. Artefactos creados o modificados.
5. Validaciones ejecutadas.
6. Hallazgos.
7. Estado final.
8. Próximo objetivo.

El presente archivo constituye la bitácora del proyecto y no reemplaza la documentación técnica específica de cada componente.
