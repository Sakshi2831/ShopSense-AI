from pydantic import BaseModel


class Product(BaseModel):
    product_id: str | None = None
    title: str
    price: str | None = None
    extracted_price: float | None = None
    source: str | None = None
    rating: float | None = None
    reviews: int | None = None
    thumbnail: str | None = None
    product_link: str | None = None
    delivery: str | None = None


class ProductSearchResponse(BaseModel):
    query: str
    total_results: int
    products: list[Product]