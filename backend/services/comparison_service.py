from backend.services.resolution_service import (
    resolve_products
)


def calculate_savings(
    original_price: float,
    new_price: float
) -> dict:

    savings = max(0, original_price - new_price)

    savings_percentage = (
        (savings / original_price) * 100
        if original_price > 0
        else 0
    )

    return {
        "savings": round(savings, 2),
        "savings_percentage": round(
            savings_percentage, 2
        )
    }


def compare_products(
    selected_product: dict,
    candidate_products: list[dict]
) -> dict:

    same_products = []
    different_variants = []
    similar_products = []

    original_price = selected_product.get(
        "extracted_price"
    )

    for candidate in candidate_products:

        # Skip the selected listing itself
        if (
            selected_product.get("product_id")
            and selected_product.get("product_id")
            == candidate.get("product_id")
            and selected_product.get("source")
            == candidate.get("source")
        ):
            continue

        result = resolve_products(
            selected_product["title"],
            candidate["title"]
        )

        classification = result["classification"]

        if classification == "unrelated_product":
            continue

        candidate_price = candidate.get(
            "extracted_price"
        )

        comparison = {
            **candidate,
            "similarity_score": result[
                "final_similarity"
            ],
            "classification": classification,
            "attribute_conflicts": result[
                "attribute_conflicts"
            ],
            "savings": None,
            "savings_percentage": None
        }

        if classification == "same_product_candidate":

            if (
                original_price is not None
                and candidate_price is not None
                and original_price > 0
                and candidate_price >= 0
            ):
                comparison.update(
                    calculate_savings(
                        original_price,
                        candidate_price
                    )
                )

            same_products.append(comparison)

        elif classification == "different_variant":

            different_variants.append(comparison)

        elif classification == "similar_product":

            similar_products.append(comparison)

    # Sort same-product candidates by price
    same_products.sort(
        key=lambda product: (
            product["extracted_price"]
            if product.get("extracted_price")
            is not None
            else float("inf")
        )
    )

    # Sort alternatives by similarity
    similar_products.sort(
        key=lambda product: product[
            "similarity_score"
        ],
        reverse=True
    )

    cheaper_products = [
        product
        for product in same_products
        if (product["savings"] or 0) > 0
    ]

    best_deal = (
        cheaper_products[0]
        if cheaper_products
        else None
    )

    return {
        "selected_product": selected_product,
        "same_products": same_products,
        "different_variants": different_variants,
        "similar_products": similar_products,
        "best_deal": best_deal
    }