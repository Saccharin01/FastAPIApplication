from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database.database import Base

class ViennaCode(Base):
    __tablename__ = "vienna_code_table"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("product_table.id"))
    code = Column(String, nullable=True)

    product = relationship("Product", back_populates="vienna_codes")