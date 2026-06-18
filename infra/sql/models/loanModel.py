from sqlalchemy import String, ForeignKey, DateTime
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column


class Base(DeclarativeBase):
    pass

class Loan(Base):
    __tablename__ = "loans"
    
    id: Mapped[int]