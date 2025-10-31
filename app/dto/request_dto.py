from pydantic import BaseModel

class ProductRequestDTO(BaseModel):
    product_name: str
    product_name_eng: str | None = None
    application_number: str | None = None
    register_status: str | None = None