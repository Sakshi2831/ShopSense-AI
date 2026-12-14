from fastapi import APIRouter, HTTPException, Query

from backend.services.product_service import search_products
from backend.services.comparison_service import compare_products

from backend.schemas.product import (
    ProductSearchResponse,
    ProductComparisonRequest,
    ProductComparisonResponse
)


router = APIRouter(
    prefix="/api/products",
    tags=["Products"]
)


# Search products
@router.get(
    "/search",
    response_model=ProductSearchResponse
)
def get_products(
    q: str = Query(..., min_length=2, max_length=200),
    limit: int = Query(10, ge=1, le=40)
):

    q = q.strip()

    if len(q) < 2:
        raise HTTPException(
            status_code=422,
            detail="Please enter a valid search query."
        )

    try:
        products = search_products(q, limit)

        return ProductSearchResponse(
            query=q,
            total_results=len(products),
            products=products
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )


# Compare product prices
@router.post(
    "/compare",
    response_model=ProductComparisonResponse
)
def compare_product_prices(
    request: ProductComparisonRequest
):

    selected_product = request.selected_product

    query = selected_product.title.strip()

    if len(query) < 2:
        raise HTTPException(
            status_code=422,
            detail="Invalid product title."
        )

    try:

        # Retrieve live product candidates
        candidate_products = search_products(
            query,
            request.limit
        )

        # Convert Pydantic objects into dictionaries
        selected_product_dict = (
            selected_product.model_dump()
        )

        candidate_product_dicts = [
            product.model_dump()
            for product in candidate_products
        ]

        # Execute AI comparison engine
        result = compare_products(
            selected_product_dict,
            candidate_product_dicts
        )

        # Return structured comparison response
        return ProductComparisonResponse(**result)

    except RuntimeError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )