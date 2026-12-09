from fastapi import APIRouter, HTTPException, Query

from backend.services.product_service import search_products
from backend.schemas.product import ProductSearchResponse


router = APIRouter(
    prefix="/api/products",
    tags=["Products"]
)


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