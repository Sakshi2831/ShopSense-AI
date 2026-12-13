from backend.services.matching_service import (
    calculate_product_similarity,
    normalize_text
)

from backend.services.attribute_service import (
    extract_attributes
)


HIGH_SIMILARITY = 0.90
MIN_SIMILARITY = 0.55


def find_attribute_conflicts(
    attributes1: dict,
    attributes2: dict
) -> list[str]:

    conflicts = []

    for key in [
        "brand",
        "colors",
        "capacities_gb",
        "size"
    ]:

        value1 = attributes1.get(key)
        value2 = attributes2.get(key)

        if value1 and value2 and value1 != value2:
            conflicts.append(key)

    return conflicts


def resolve_products(
    title1: str,
    title2: str
) -> dict:

    similarity = calculate_product_similarity(
        title1,
        title2
    )

    score = similarity["final_similarity"]

    attributes1 = extract_attributes(title1)
    attributes2 = extract_attributes(title2)

    conflicts = find_attribute_conflicts(
        attributes1,
        attributes2
    )

    same_title_tokens = (
        sorted(normalize_text(title1).split())
        ==
        sorted(normalize_text(title2).split())
    )

    same_known_brand = (
        attributes1["brand"] is not None
        and attributes1["brand"] == attributes2["brand"]
    )

    if score < MIN_SIMILARITY:

        classification = "unrelated_product"

    elif "brand" in conflicts:

        classification = "similar_product"

    elif (
        score >= HIGH_SIMILARITY
        and conflicts
        and same_known_brand
    ):

        classification = "different_variant"

    elif (
        score >= HIGH_SIMILARITY
        and not conflicts
        and same_title_tokens
        and same_known_brand
    ):

        classification = "same_product_candidate"

    else:

        classification = "similar_product"

    return {
        "product1": title1,
        "product2": title2,
        **similarity,
        "attributes1": attributes1,
        "attributes2": attributes2,
        "attribute_conflicts": conflicts,
        "classification": classification
    }