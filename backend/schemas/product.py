from pydantic import BaseModel, Field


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


class ProductComparisonRequest(BaseModel):
    selected_product: Product
    limit: int = Field(default=20, ge=1, le=40)


class ComparedProduct(Product):
    similarity_score: float
    classification: str
    attribute_conflicts: list[str] = Field(
        default_factory=list
    )
    savings: float | None = None
    savings_percentage: float | None = None


class ProductComparisonResponse(BaseModel):
    selected_product: Product
    same_products: list[ComparedProduct]
    different_variants: list[ComparedProduct]
    similar_products: list[ComparedProduct]
    best_deal: ComparedProduct | None = None