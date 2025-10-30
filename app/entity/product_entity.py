from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.database.database import Base

class Product(Base):
    __tablename__ = "product_table"

    id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String, nullable=True)
    product_name_eng = Column(String, nullable=True)
    application_number = Column(String, unique=True, nullable=True)
    application_date = Column(String, nullable=True)
    register_status = Column(String, nullable=True)
    publication_number = Column(String, nullable=True)
    publication_date = Column(String, nullable=True)

    registrations = relationship("Registration", back_populates="product")
    asigns = relationship("Asign", back_populates="product")
    priorities = relationship("Priority", back_populates="product")
    vienna_codes = relationship("ViennaCode", back_populates="product")