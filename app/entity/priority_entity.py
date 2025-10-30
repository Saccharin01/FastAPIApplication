from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database.database import Base

class Priority(Base):
    __tablename__ = "priority_table"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("product_table.id"))
    claim_number = Column(String, nullable=True)
    claim_date = Column(String, nullable=True)

    product = relationship("Product", back_populates="priorities")