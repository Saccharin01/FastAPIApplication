from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.database import get_db
from app.service.product_service import ProductService
from app.dto.response_dto import ProductResponseDTO

router = APIRouter()

# GET /products
@router.get("/", response_model=list[ProductResponseDTO])
def get_all_products(db: Session = Depends(get_db)):
    service = ProductService(db)
    return service.get_all_products()

# GET /products/{product_id}
@router.get("/{product_id}", response_model=ProductResponseDTO)
def get_product(product_id: int, db: Session = Depends(get_db)):
    service = ProductService(db)
    product = service.get_product_by_id(product_id)

    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    return ProductResponseDTO.model_validate(product)
