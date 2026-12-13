import re


COLORS = [
    "black", "white", "blue", "red",
    "green", "pink", "yellow", "brown",
    "grey", "gray", "purple", "orange",
    "beige", "navy", "maroon", "silver",
    "gold", "cream"
]

BRANDS = [
    "samsung", "apple", "oneplus",
    "xiaomi", "realme", "vivo", "oppo",
    "motorola", "nike", "adidas", "puma",
    "zara", "h&m", "van heusen",
    "fab lestreet", "fablestreet",
    "levi's", "kotty", "kizyoo"
]


def extract_attributes(title: str) -> dict:

    text = title.lower().strip()

    # Extract brand
    brand = None

    for item in BRANDS:
        if re.search(
            rf"\b{re.escape(item)}\b", text
        ):
            brand = item
            break

    # Extract colors
    colors = []

    for color in COLORS:
        if re.search(rf"\b{color}\b", text):
            colors.append(
                "grey" if color == "gray" else color
            )

    colors = sorted(set(colors))

    # Extract storage or memory capacities
    capacities = re.findall(
        r"\b(\d+)\s*(gb|tb)\b",
        text
    )

    capacities_gb = sorted(set(
        int(value) * 1024
        if unit == "tb"
        else int(value)
        for value, unit in capacities
    ))

    # Extract explicitly labelled clothing size
    size_match = re.search(
        r"\bsize\s*[:\-]?\s*"
        r"(xxxl|xxl|xl|xs|s|m|l|\d{2})\b",
        text
    )

    size = (
        size_match.group(1).upper()
        if size_match
        else None
    )

    return {
        "brand": brand,
        "colors": colors,
        "capacities_gb": capacities_gb,
        "size": size
    }