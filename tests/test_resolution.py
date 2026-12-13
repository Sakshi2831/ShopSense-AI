from backend.services.resolution_service import (
    resolve_products
)


test_cases = [
    (
        "Samsung Galaxy S24 128GB Black",
        "Samsung Galaxy S24 Black 128GB"
    ),
    (
        "Samsung Galaxy S24 128GB",
        "Samsung Galaxy S24 256GB"
    ),
    (
        "Women black formal trousers",
        "Ladies black office pants"
    ),
    (
        "Women black formal trousers",
        "Wireless Bluetooth headphones"
    ),
    (
        "Nike White Running Shoes",
        "Adidas White Running Shoes"
    ),
    (
        "Van Heusen Black Formal Trousers Size M",
        "Van Heusen Black Formal Trousers Size L"
    )
]


for title1, title2 in test_cases:

    result = resolve_products(title1, title2)

    print("\n" + "=" * 60)

    print("Product 1:", title1)
    print("Product 2:", title2)

    print(
        "Final Similarity:",
        result["final_similarity"]
    )

    print(
        "Attribute Conflicts:",
        result["attribute_conflicts"]
    )

    print(
        "Classification:",
        result["classification"]
    )