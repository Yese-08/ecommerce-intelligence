@"
# Data Source

## 1. Propósito

Este documento registra la fuente de datos utilizada por el proyecto
Ecommerce Intelligence y define sus características técnicas, alcance,
criterios de calidad y limitaciones.

---

## 2. Fuente

Brazilian E-Commerce Public Dataset by Olist.

La fuente corresponde a datos públicos anonimizados de comercio electrónico
proporcionados por Olist y publicados en Kaggle.

---

## 3. Dataset

**Nombre:** Brazilian E-Commerce Public Dataset by Olist

**Proveedor:** Olist

**Plataforma de distribución:** Kaggle

**URL de origen:**

https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

**Tipo de fuente:** Dataset público de datos transaccionales de comercio
electrónico.

---

## 4. Descripción

El dataset contiene aproximadamente 100.000 pedidos realizados entre 2016
y 2018 en diferentes marketplaces de Brasil.

La información permite analizar un pedido desde múltiples dimensiones,
incluyendo:

- Estado del pedido.
- Fechas del ciclo de compra.
- Productos.
- Precios.
- Costos de transporte.
- Métodos de pago.
- Clientes.
- Ubicación geográfica.
- Vendedores.
- Reseñas y satisfacción del cliente.

Los datos comerciales fueron anonimizados.

---

## 5. Período de los datos

El dataset cubre operaciones realizadas entre 2016 y 2018.

La fecha exacta de cobertura será validada durante la fase de ingesta y
perfilamiento de datos.

---

## 6. Granularidad

El dataset no posee una única granularidad.

La información se encuentra normalizada en diferentes entidades:

- Cliente.
- Pedido.
- Línea de pedido.
- Producto.
- Vendedor.
- Pago.
- Reseña.
- Ubicación geográfica.

Un pedido puede contener múltiples productos y un producto dentro de un
pedido puede estar asociado a diferentes vendedores.

Por esta razón, los análisis deberán respetar la granularidad de cada tabla
para evitar duplicación de métricas.

---

## 7. Archivos esperados

La fuente contiene los siguientes archivos principales:

- olist_customers_dataset.csv
- olist_geolocation_dataset.csv
- olist_order_items_dataset.csv
- olist_order_payments_dataset.csv
- olist_order_reviews_dataset.csv
- olist_orders_dataset.csv
- olist_products_dataset.csv
- olist_sellers_dataset.csv
- product_category_name_translation.csv

La fuente publica estos archivos como parte del dataset de comercio
electrónico.

---

## 8. Entidades principales

### Customers

Información de clientes y ubicación.

Clave principal lógica:

- customer_id

Identificador de cliente para análisis de recompra:

- customer_unique_id

---

### Orders

Información del pedido y su ciclo de vida.

Incluye:

- order_id
- customer_id
- order_status
- order_purchase_timestamp
- order_approved_at
- order_delivered_carrier_date
- order_delivered_customer_date
- order_estimated_delivery_date

---

### Order Items

Detalle de productos asociados a cada pedido.

Incluye información como:

- order_id
- product_id
- seller_id
- price
- freight_value

Esta tabla representa una granularidad de línea de pedido.

---

### Products

Información descriptiva de productos.

Incluye:

- product_id
- product_category_name
- product_weight_g
- product_length_cm
- product_height_cm
- product_width_cm

---

### Sellers

Información geográfica de vendedores.

Incluye:

- seller_id
- seller_zip_code_prefix
- seller_city
- seller_state

---

### Payments

Información relacionada con los pagos.

Incluye:

- order_id
- payment_sequential
- payment_type
- payment_installments
- payment_value

---

### Reviews

Información relacionada con la satisfacción del cliente.

Incluye:

- review_id
- order_id
- review_score
- review_comment_title
- review_comment_message
- review_creation_date
- review_answer_timestamp

---

### Geolocation

Información geográfica asociada a códigos postales brasileños.

Incluye:

- geolocation_zip_code_prefix
- geolocation_lat
- geolocation_lng
- geolocation_city
- geolocation_state

---

## 9. Objetivos analíticos

La fuente permitirá investigar inicialmente:

### Ventas

- Evolución de ingresos.
- Volumen de pedidos.
- Unidades vendidas.
- Ticket promedio.
- Ingresos por categoría.
- Ingresos por producto.

### Clientes

- Número de clientes únicos.
- Frecuencia de compra.
- Clientes recurrentes.
- Valor generado por cliente.
- Segmentación de clientes.

### Productos

- Categorías de mayor facturación.
- Productos de mayor rendimiento.
- Relación entre precio y volumen.
- Distribución de productos vendidos.

### Logística

- Tiempo de entrega.
- Retrasos.
- Diferencia entre fecha estimada y fecha real.
- Relación entre entrega y satisfacción.

### Pagos

- Métodos de pago.
- Valor promedio por método.
- Número de cuotas.
- Distribución de ingresos por método.

### Satisfacción

- Distribución de calificaciones.
- Relación entre retrasos y review_score.
- Categorías con mayor incidencia de bajas calificaciones.

---

## 10. Indicadores derivados

Los principales indicadores previstos son:

- Revenue.
- Number of Orders.
- Average Order Value.
- Units Sold.
- Unique Customers.
- Repeat Customer Rate.
- Revenue per Customer.
- Average Review Score.
- Average Delivery Time.
- Late Delivery Rate.
- Revenue by Category.
- Revenue by Payment Method.

Los indicadores serán definidos formalmente durante la fase de modelado
analítico para garantizar que cada métrica utilice la granularidad correcta.

---

## 11. Calidad de datos

Durante la ingesta y perfilamiento se validarán:

- Valores nulos.
- Registros duplicados.
- Tipos de datos.
- Valores negativos o inválidos.
- Valores atípicos.
- Consistencia de fechas.
- Integridad referencial.
- Claves duplicadas.
- Registros huérfanos.
- Consistencia entre pedidos y líneas de pedido.
- Consistencia entre productos y categorías.
- Consistencia entre pedidos y pagos.
- Consistencia entre pedidos y reseñas.

---

## 12. Limitaciones conocidas

- Los datos corresponden a un período histórico y no representan el
  comportamiento actual del comercio electrónico.
- Los datos fueron anonimizados.
- La identificación de clientes debe realizarse utilizando
  customer_unique_id para estudiar comportamiento de recompra.
- Un pedido puede contener múltiples líneas de producto.
- Un pedido puede involucrar diferentes vendedores.
- No todos los pedidos necesariamente poseen reseña.
- La información geográfica se basa en códigos postales y no necesariamente
  representa una ubicación exacta.
- Las métricas financieras deben analizarse considerando correctamente
  precio, flete y pagos para evitar doble conteo.

---

## 13. Licencia y condiciones de uso

La licencia y las condiciones de uso deberán verificarse directamente en
la ficha oficial del dataset antes de distribuir los datos o derivados
dentro del repositorio.

Los archivos originales no serán incluidos directamente en Git.

---

## 14. Estrategia de almacenamiento

Los datos originales se almacenarán localmente en:

data/raw/

Los datos transformados se almacenarán en:

data/processed/

Los archivos originales estarán excluidos mediante .gitignore.

El repositorio conservará únicamente código, documentación, consultas,
notebooks, configuraciones y artefactos permitidos.

---

## 15. Reproducibilidad

El proceso de análisis deberá poder reproducirse mediante:

1. Obtención de la fuente original.
2. Ingesta de los archivos.
3. Validación de calidad.
4. Transformación.
5. Carga en las estructuras analíticas.
6. Ejecución de consultas SQL.
7. Ejecución de notebooks.
8. Generación de resultados y visualizaciones.

Las dependencias Python se administrarán mediante:

requirements.txt

---

## 16. Estado de la fuente

**Estado: APROBADA COMO FUENTE DE DESARROLLO**

La fuente cumple preliminarmente con los requerimientos funcionales del
proyecto y proporciona suficiente información para desarrollar análisis
de ventas, clientes, productos, pagos, logística y satisfacción.

La validación detallada de calidad y estructura se realizará durante la
fase de ingesta y perfilamiento.

---

## 17. Referencia

Olist. Brazilian E-Commerce Public Dataset by Olist.

Fuente pública:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
"@ | Set-Content docs\data-source.md -Encoding UTF8
