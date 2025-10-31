from typing import Optional, List
from pydantic import BaseModel

class RegistrationDTO(BaseModel):
    registration_number: Optional[str]
    registration_date: Optional[str]
    registration_pub_number: Optional[str]
    registration_pub_date: Optional[str]
    international_reg_date: Optional[str]
    international_reg_numbers: Optional[str]

    model_config = {"from_attributes": True}


class AsignDTO(BaseModel):
    code: Optional[str]
    type: Optional[str]

    model_config = {"from_attributes": True}


class PriorityDTO(BaseModel):
    claim_number: Optional[str]
    claim_date: Optional[str]

    model_config = {"from_attributes": True}


class ViennaCodeDTO(BaseModel):
    code: Optional[str]

    model_config = {"from_attributes": True}


class ProductResponseDTO(BaseModel):
    id: int
    product_name: Optional[str]
    product_name_eng: Optional[str]
    application_number: Optional[str]
    application_date: Optional[str]
    register_status: Optional[str]
    publication_number: Optional[str]
    publication_date: Optional[str]

    registrations: List[RegistrationDTO] = []
    asigns: List[AsignDTO] = []
    priorities: List[PriorityDTO] = []
    vienna_codes: List[ViennaCodeDTO] = []

    model_config = {"from_attributes": True}