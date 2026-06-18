from sqlalchemy import String, ForeignKey, DateTime, Integer
from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column


class Base(DeclarativeBase):
    pass

class Loan(Base):
    __tablename__ = "loans"
    
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.id"))
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    loan_date: Mapped[DateTime] = mapped_column(DateTime)
    loan_start_date: Mapped[DateTime] = mapped_column(DateTime)
    loan_experired_date: Mapped[DateTime] = mapped_column(DateTime)
    devolution_code: Mapped[str] = mapped_column(String(5), unique=True)
