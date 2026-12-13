from backend.services.attribute_service import (
    extract_attributes
)


test_titles = [
    "Samsung Galaxy S24 128GB Black",
    "Samsung Galaxy S24 256GB Black",
    "Apple iPhone 16 128 GB Blue",
    "Van Heusen Women Black Formal Trousers Size M",
    "Nike White Running Shoes Size  UK 7",
    "Samsung Galaxy S24 8GB RAM 256GB Storage"
]


for title in test_titles:

    print("\n" + "=" * 60)

    print("Product:", title)

    attributes = extract_attributes(title)

    for key, value in attributes.items():
        print(f"{key}: {value}")