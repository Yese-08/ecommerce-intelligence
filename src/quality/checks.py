import pandas as pd

from .rules import (
    validate_date_order,
    validate_foreign_key,
    validate_non_negative,
    validate_not_null,
    validate_numeric_range,
    validate_unique,
)


def check_primary_keys(
    datasets: dict[str, pd.DataFrame],
) -> dict:
    """
    Valida unicidad de las principales claves del modelo Olist.
    """

    return {
        "orders.order_id": validate_unique(
            datasets["orders"],
            "order_id",
        ),
        "customers.customer_id": validate_unique(
            datasets["customers"],
            "customer_id",
        ),
        "products.product_id": validate_unique(
            datasets["products"],
            "product_id",
        ),
        "sellers.seller_id": validate_unique(
            datasets["sellers"],
            "seller_id",
        ),
    }


def check_required_fields(
    datasets: dict[str, pd.DataFrame],
) -> dict:
    """
    Valida campos críticos que no deberían ser nulos.
    """

    return {
        "orders.order_id": validate_not_null(
            datasets["orders"],
            "order_id",
        ),
        "orders.customer_id": validate_not_null(
            datasets["orders"],
            "customer_id",
        ),
        "order_items.order_id": validate_not_null(
            datasets["order_items"],
            "order_id",
        ),
        "order_items.product_id": validate_not_null(
            datasets["order_items"],
            "product_id",
        ),
        "order_items.seller_id": validate_not_null(
            datasets["order_items"],
            "seller_id",
        ),
        "products.product_id": validate_not_null(
            datasets["products"],
            "product_id",
        ),
    }


def check_foreign_keys(
    datasets: dict[str, pd.DataFrame],
) -> dict:
    """
    Valida las relaciones entre las entidades principales.
    """

    return {
        "orders.customer_id -> customers.customer_id":
            validate_foreign_key(
                datasets["orders"],
                "customer_id",
                datasets["customers"],
                "customer_id",
            ),

        "order_items.order_id -> orders.order_id":
            validate_foreign_key(
                datasets["order_items"],
                "order_id",
                datasets["orders"],
                "order_id",
            ),

        "order_items.product_id -> products.product_id":
            validate_foreign_key(
                datasets["order_items"],
                "product_id",
                datasets["products"],
                "product_id",
            ),

        "order_items.seller_id -> sellers.seller_id":
            validate_foreign_key(
                datasets["order_items"],
                "seller_id",
                datasets["sellers"],
                "seller_id",
            ),

        "order_payments.order_id -> orders.order_id":
            validate_foreign_key(
                datasets["order_payments"],
                "order_id",
                datasets["orders"],
                "order_id",
            ),

        "order_reviews.order_id -> orders.order_id":
            validate_foreign_key(
                datasets["order_reviews"],
                "order_id",
                datasets["orders"],
                "order_id",
            ),
    }


def check_numeric_domains(
    datasets: dict[str, pd.DataFrame],
) -> dict:
    """
    Valida rangos y dominios numéricos del modelo.
    """

    return {
        "order_items.price":
            validate_non_negative(
                datasets["order_items"],
                "price",
            ),

        "order_items.freight_value":
            validate_non_negative(
                datasets["order_items"],
                "freight_value",
            ),

        "order_payments.payment_value":
            validate_non_negative(
                datasets["order_payments"],
                "payment_value",
            ),

        "order_payments.payment_installments":
            validate_non_negative(
                datasets["order_payments"],
                "payment_installments",
            ),

        "order_reviews.review_score":
            validate_numeric_range(
                datasets["order_reviews"],
                "review_score",
                minimum=1,
                maximum=5,
            ),
    }


def check_temporal_consistency(
    datasets: dict[str, pd.DataFrame],
) -> dict:
    """
    Valida consistencia temporal del ciclo de pedidos.
    """

    orders = datasets["orders"]

    return {
        "purchase_to_approval":
            validate_date_order(
                orders,
                "order_purchase_timestamp",
                "order_approved_at",
            ),

        "purchase_to_delivery":
            validate_date_order(
                orders,
                "order_purchase_timestamp",
                "order_delivered_customer_date",
            ),

        "estimated_delivery":
            validate_date_order(
                orders,
                "order_purchase_timestamp",
                "order_estimated_delivery_date",
            ),
    }


def run_all_checks(
    datasets: dict[str, pd.DataFrame],
) -> dict:
    """
    Ejecuta todas las categorías de controles.
    """

    return {
        "primary_keys": check_primary_keys(
            datasets
        ),

        "required_fields": check_required_fields(
            datasets
        ),

        "foreign_keys": check_foreign_keys(
            datasets
        ),

        "numeric_domains": check_numeric_domains(
            datasets
        ),

        "temporal_consistency":
            check_temporal_consistency(
                datasets
            ),
    }