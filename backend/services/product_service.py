import os
import requests

from pathlib import Path
from dotenv import load_dotenv
from backend.schemas.product import Product


# Load environment variables from the project root
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / ".env")

SERPAPI_URL = "https://serpapi.com/search.json"


def search_products(
    query: str,
    limit: int = 10
) -> list[Product]:

    api_key = os.getenv("SERPAPI_API_KEY")

    if not api_key:
        raise RuntimeError("SerpApi API key is missing.")

    params = {
        "engine": "google_shopping",
        "q": query,
        "gl": "in",
        "hl": "en",
        "api_key": api_key
    }

    try:
        response = requests.get(
            SERPAPI_URL,
            params=params,
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

    except requests.RequestException:
        raise RuntimeError(
            "Unable to retrieve shopping data."
        ) from None

    except ValueError:
        raise RuntimeError(
            "Invalid response from shopping provider."
        ) from None

    if data.get("error"):
        raise RuntimeError(
            "Shopping provider returned an error."
        )

    shopping_results = data.get("shopping_results", [])

    products = []
    seen_products = set()

    for item in shopping_results:

        if not item.get("title"):
            continue
                # Create a key to identify duplicate listings
        duplicate_key = (
            " ".join(item.get("title", "").lower().split()),
            (item.get("source") or "").lower().strip(),
            item.get("extracted_price")
        )

        # Skip duplicate listings
        if duplicate_key in seen_products:
            continue

        seen_products.add(duplicate_key)

        product = Product(
            product_id=item.get("product_id"),
            title=item.get("title"),
            price=item.get("price"),
            extracted_price=item.get("extracted_price"),
            source=item.get("source"),
            rating=item.get("rating"),
            reviews=item.get("reviews"),
            thumbnail=item.get("thumbnail"),
            product_link=item.get("product_link"),
            delivery=item.get("delivery")
        )

        products.append(product)

        if len(products) >= limit:
            break

    return products