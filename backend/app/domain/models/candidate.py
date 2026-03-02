"""Candidate database model."""

import enum
import uuid
from datetime import datetime

from sqlalchemy import Boolean, DateTime, Enum, Float, ForeignKey, String, Text, func
from sqlalchemy.dialects.postgresql import JSON, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Recommendation(str, enum.Enum):
    HIRE = "hire"
    CONSIDER = "consider"
    REJECT = "reject"


class Candidate(Base):
    __tablename__ = "candidates"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, default=uuid.uuid4
    )
    vacancy_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("vacancies.id", ondelete="CASCADE"), index=True
    )

    name: Mapped[str | None] = mapped_column(String(255))
    email: Mapped[str | None] = mapped_column(String(255))
    phone: Mapped[str | None] = mapped_column(String(50))
    s3_key: Mapped[str] = mapped_column(String(500))
    original_filename: Mapped[str] = mapped_column(String(255))
    cv_text: Mapped[str | None] = mapped_column(Text)

    match_score: Mapped[float | None] = mapped_column(Float)
    strengths: Mapped[dict | None] = mapped_column(JSON)
    gaps: Mapped[dict | None] = mapped_column(JSON)
    hard_skills: Mapped[dict | None] = mapped_column(JSON)
    soft_skills: Mapped[dict | None] = mapped_column(JSON)
    experience_years: Mapped[float | None] = mapped_column(Float)
    education_level: Mapped[str | None] = mapped_column(String(100))
    interview_questions: Mapped[dict | None] = mapped_column(JSON)
    recommendation: Mapped[Recommendation | None] = mapped_column(
        Enum(Recommendation, name="recommendation_enum")
    )
    summary: Mapped[str | None] = mapped_column(Text)
    analyzed: Mapped[bool] = mapped_column(Boolean, default=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    vacancy: Mapped["Vacancy"] = relationship(back_populates="candidates")
    chunks: Mapped[list["DocumentChunk"]] = relationship(
        back_populates="candidate", cascade="all, delete-orphan"
    )
