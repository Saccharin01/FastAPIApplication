from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database.database import Base

class Asign(Base):
    __tablename__ = "asign_table"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("product_table.id"))
    code = Column(String, nullable=True)
    type = Column(String, nullable=True)

    product = relationship("Product", back_populates="asigns")