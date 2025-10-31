from sqlalchemy.orm import Session, joinedload
from app.entity.product_entity import Product
from app.dto.request_dto import ProductRequestDTO

class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def find_all(self):
        return self.db.query(Product).all()

    def find_by_id(self, product_id: int):
        return (
            self.db.query(Product)
            .options(
                joinedload(Product.registrations),
                joinedload(Product.priorities),
                joinedload(Product.asigns),
                joinedload(Product.vienna_codes),
            )
            .filter(Product.id == product_id)
            .first()
        )

    def create(self, request: ProductRequestDTO):
        new_product = Product(
            product_name=request.product_name,
            product_name_eng=request.product_name_eng,
            application_number=request.application_number,
            register_status=request.register_status,
        )
        self.db.add(new_product)
        self.db.commit()
        self.db.refresh(new_product)
        return new_product