from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database.database import Base

class Registration(Base):
    __tablename__ = "registration_table"

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("product_table.id"))
    registration_number = Column(String, nullable=True)
    registration_date = Column(String, nullable=True)
    registration_pub_number = Column(String, nullable=True)
    registration_pub_date = Column(String, nullable=True)
    international_reg_date = Column(String, nullable=True)
    international_reg_numbers = Column(String, nullable=True)

    product = relationship("Product", back_populates="registrations")