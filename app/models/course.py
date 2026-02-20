from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base


class Course(Base):
    __tablename__ = 'course'
    id: Mapped[int] = mapped_column(autoincrement=True, primary_key=True)
    name: Mapped[str]
    price: Mapped[int]
    duration: Mapped[int]
    is_active: Mapped[bool] = mapped_column(default=True)