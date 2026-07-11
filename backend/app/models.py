import enum
import uuid
from datetime import date

from sqlalchemy import (
    Column, String, Date, Integer, ForeignKey, DateTime, Enum, UniqueConstraint, func
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database import Base


class FrequencyEnum(str, enum.Enum):
    daily = "daily"
    weekdays = "weekdays"
    weekly = "weekly"


class Habit(Base):
    __tablename__ = "habits"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(120), nullable=False)
    description = Column(String(500), nullable=True)
    color = Column(String(20), nullable=False, default="#F2A65A")
    frequency = Column(Enum(FrequencyEnum), nullable=False, default=FrequencyEnum.daily)
    target_per_period = Column(Integer, nullable=False, default=1)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    archived = Column(Integer, nullable=False, default=0)  # 0/1 boolean flag

    logs = relationship("HabitLog", back_populates="habit", cascade="all, delete-orphan")


class HabitLog(Base):
    __tablename__ = "habit_logs"
    __table_args__ = (UniqueConstraint("habit_id", "log_date", name="uq_habit_date"),)

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    habit_id = Column(UUID(as_uuid=True), ForeignKey("habits.id", ondelete="CASCADE"), nullable=False)
    log_date = Column(Date, nullable=False, default=date.today)
    completed = Column(Integer, nullable=False, default=1)  # 0/1 boolean flag
    note = Column(String(300), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    habit = relationship("Habit", back_populates="logs")
