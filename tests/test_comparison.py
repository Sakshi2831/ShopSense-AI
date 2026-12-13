import json

from backend.services.comparison_service import (
    compare_products
)


selected_product = {
    "product_id": "101",
    "title": "Samsung Galaxy S24 128GB Black",
    "source": "Amazon",
    "extracted_price": 49999
}


candidate_products = [

    {
        "product_id": "102",
        "title": "Samsung Galaxy S24 Black 128GB",
        "source": "Flipkart",
        "extracted_price": 45999
    },

    {
        "product_id": "103",
        "title": "Samsung Galaxy S24 128GB Black",
        "source": "Reliance Digital",
        "extracted_price": 47999
    },

    {
        "product_id": "104",
        "title": "Samsung Galaxy S24 256GB Black",
        "source": "Croma",
        "extracted_price": 52999
    },

    {
        "product_id": "105",
        "title": "Samsung Galaxy S23 128GB Black",
        "source": "Amazon",
        "extracted_price": 34999
    },

    {
        "product_id": "106",
        "title": "Wireless Bluetooth Headphones",
        "source": "Flipkart",
        "extracted_price": 1999
    }

]


result = compare_products(
    selected_product,
    candidate_products
)


print(json.dumps(
    result,
    indent=4,
    ensure_ascii=False
))


# Automated validation
assert len(result["same_products"]) == 2

assert len(result["different_variants"]) == 1

assert len(result["similar_products"]) == 1

assert result["best_deal"]["source"] == "Flipkart"

assert result["best_deal"]["savings"] == 4000

print("\nAll comparison tests passed!")