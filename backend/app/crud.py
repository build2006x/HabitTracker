import uuid
from datetime import date, timedelta

from sqlalchemy.orm import Session
from sqlalchemy import select

from app.models import Habit, HabitLog
from app.schemas import HabitCreate, HabitUpdate, LogCreate
from app.streaks import compute_streaks


def get_habit(db: Session, habit_id: uuid.UUID) -> Habit | None:
    return db.get(Habit, habit_id)


def list_habits(db: Session, include_archived: bool = False) -> list[Habit]:
    stmt = select(Habit)
    if not include_archived:
        stmt = stmt.where(Habit.archived == 0)
    stmt = stmt.order_by(Habit.created_at.desc())
    return list(db.scalars(stmt))


def create_habit(db: Session, payload: HabitCreate) -> Habit:
    habit = Habit(**payload.model_dump())
    db.add(habit)
    db.commit()
    db.refresh(habit)
    return habit


def update_habit(db: Session, habit: Habit, payload: HabitUpdate) -> Habit:
    data = payload.model_dump(exclude_unset=True)
    if "archived" in data:
        data["archived"] = int(bool(data["archived"]))
    for field, value in data.items():
        setattr(habit, field, value)
    db.commit()
    db.refresh(habit)
    return habit


def delete_habit(db: Session, habit: Habit) -> None:
    db.delete(habit)
    db.commit()


def upsert_log(db: Session, habit: Habit, payload: LogCreate) -> HabitLog:
    existing = db.scalar(
        select(HabitLog).where(
            HabitLog.habit_id == habit.id, HabitLog.log_date == payload.log_date
        )
    )
    if existing:
        existing.completed = int(payload.completed)
        existing.note = payload.note
        db.commit()
        db.refresh(existing)
        return existing

    log = HabitLog(
        habit_id=habit.id,
        log_date=payload.log_date,
        completed=int(payload.completed),
        note=payload.note,
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    return log


def delete_log(db: Session, habit: Habit, log_date: date) -> bool:
    existing = db.scalar(
        select(HabitLog).where(
            HabitLog.habit_id == habit.id, HabitLog.log_date == log_date
        )
    )
    if not existing:
        return False
    db.delete(existing)
    db.commit()
    return True


def habit_with_stats(habit: Habit, recent_days: int = 30) -> dict:
    streak = compute_streaks(habit.logs)
    cutoff = date.today() - timedelta(days=recent_days)
    recent_logs = sorted(
        [log for log in habit.logs if log.log_date >= cutoff],
        key=lambda l: l.log_date,
    )
    return {
        "id": habit.id,
        "name": habit.name,
        "description": habit.description,
        "color": habit.color,
        "frequency": habit.frequency,
        "target_per_period": habit.target_per_period,
        "created_at": habit.created_at,
        "archived": bool(habit.archived),
        "streak": streak,
        "recent_logs": [
            {"id": l.id, "log_date": l.log_date, "completed": bool(l.completed), "note": l.note}
            for l in recent_logs
        ],
    }
