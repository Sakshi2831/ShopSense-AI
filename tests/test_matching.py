from backend.services.matching_service import (
    calculate_product_similarity
)


test_cases = [
    (
        "Samsung Galaxy S24 128GB Black",
        "Samsung Galaxy S24 Black 128GB"
    ),
    (
        "Women black formal trousers",
        "Ladies black office pants"
    ),
    (
        "Samsung Galaxy S24 128GB",
        "Samsung Galaxy S24 256GB"
    ),
    (
        "Women black formal trousers",
        "Wireless Bluetooth headphones"
    )
]


for title1, title2 in test_cases:

    result = calculate_product_similarity(
        title1,
        title2
    )

    print("\n" + "=" * 60)

    print("Product 1:", title1)
    print("Product 2:", title2)

    print(
        "Semantic Similarity:",
        result["semantic_similarity"]
    )

    print(
        "Fuzzy Similarity:",
        result["fuzzy_similarity"]
    )

    print(
        "Final Similarity:",
        result["final_similarity"]
    )