from sqlalchemy import ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base

class StudentProfile(Base):
    __tablename__ = "student_profiles"

    profile_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    address: Mapped[str] = mapped_column(String(255), nullable=False)
    phone: Mapped[str] = mapped_column(String(20), nullable=False)

    # UNIQUE on student_id makes this a true one-to-one relationship.
    student_id: Mapped[int] = mapped_column(
        ForeignKey("students.student_id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
    )

    student: Mapped["Student"] = relationship(
        "Student",
        back_populates="profile",
    )
