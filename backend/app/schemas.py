import uuid
from datetime import date, datetime
from typing import Optional, List

from pydantic import BaseModel, Field, ConfigDict

from app.models import FrequencyEnum


class HabitBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    description: Optional[str] = Field(None, max_length=500)
    color: str = Field(default="#F2A65A", max_length=20)
    frequency: FrequencyEnum = FrequencyEnum.daily
    target_per_period: int = Field(default=1, ge=1, le=30)


class HabitCreate(HabitBase):
    pass


class HabitUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=120)
    description: Optional[str] = Field(None, max_length=500)
    color: Optional[str] = Field(None, max_length=20)
    frequency: Optional[FrequencyEnum] = None
    target_per_period: Optional[int] = Field(None, ge=1, le=30)
    archived: Optional[bool] = None


class HabitLogOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    log_date: date
    completed: bool
    note: Optional[str] = None

    @classmethod
    def model_validate(cls, obj, *args, **kwargs):
        # coerce integer 0/1 -> bool for `completed`
        if hasattr(obj, "completed"):
            obj.completed = bool(obj.completed)
        return super().model_validate(obj, *args, **kwargs)


class StreakInfo(BaseModel):
    current_streak: int
    longest_streak: int
    completion_rate_30d: float
    total_completions: int


class HabitOut(HabitBase):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    created_at: datetime
    archived: bool
    streak: StreakInfo
    recent_logs: List[HabitLogOut] = []

    @classmethod
    def model_validate(cls, obj, *args, **kwargs):
        if hasattr(obj, "archived"):
            obj.archived = bool(obj.archived)
        return super().model_validate(obj, *args, **kwargs)


class LogCreate(BaseModel):
    log_date: date = Field(default_factory=date.today)
    completed: bool = True
    note: Optional[str] = Field(None, max_length=300)
