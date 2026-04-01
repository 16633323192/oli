from sqlalchemy import DateTime, Float, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import Base


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    source: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    source_url: Mapped[str] = mapped_column(String(500), nullable=False, unique=True)
    region: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    industry: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    budget: Mapped[float | None] = mapped_column(Float, nullable=True)
    status: Mapped[str] = mapped_column(String(50), default="discovered", index=True)
    created_at: Mapped[DateTime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    scoring: Mapped["ScoringResult"] = relationship(
        back_populates="project", uselist=False, cascade="all, delete-orphan"
    )


class ScoringResult(Base):
    __tablename__ = "scoring_results"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id", ondelete="CASCADE"), unique=True)
    qualification_match: Mapped[float] = mapped_column(Float, default=0)
    experience_match: Mapped[float] = mapped_column(Float, default=0)
    price_competitiveness: Mapped[float] = mapped_column(Float, default=0)
    response_speed: Mapped[float] = mapped_column(Float, default=0)
    profit_quality: Mapped[float] = mapped_column(Float, default=0)
    total_score: Mapped[float] = mapped_column(Float, default=0)
    level: Mapped[str] = mapped_column(String(20), default="drop")
    explanation: Mapped[str] = mapped_column(Text, default="")

    project: Mapped[Project] = relationship(back_populates="scoring")
