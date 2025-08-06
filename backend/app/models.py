from sqlalchemy import Column, Integer, String
from .database import Base

class Fee(Base):
    __tablename__ = "fees"

    id = Column(Integer, primary_key=True, index=True)
    student_name = Column(String)
    student_class = Column(String)
    amount = Column(Integer)
    payment_status = Column(String, default="Pending")
