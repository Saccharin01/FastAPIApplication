from sqlalchemy.orm import Session
from app.repository.product_repository import ProductRepository
from app.dto.request_dto import ProductRequestDTO
from app.dto.response_dto import ProductResponseDTO

class ProductService:
    def __init__(self, db: Session):
        self.repository = ProductRepository(db)

    def get_all_products(self):
        products = self.repository.find_all()
        return [ProductResponseDTO.model_validate(p) for p in products]

    def get_product_by_id(self, product_id: int):
        product = self.repository.find_by_id(product_id)
        return ProductResponseDTO.model_validate(product) if product else None

    def create_product(self, request: ProductRequestDTO):
        product = self.repository.create(request)
        return ProductResponseDTO.model_validate(product)