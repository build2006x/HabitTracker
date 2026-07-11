import uuid

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app import crud
from app.schemas import HabitCreate, HabitUpdate, HabitOut, LogCreate, HabitLogOut

router = APIRouter(prefix="/api/habits", tags=["habits"])


@router.get("", response_model=list[HabitOut])
def read_habits(include_archived: bool = Query(False), db: Session = Depends(get_db)):
    habits = crud.list_habits(db, include_archived=include_archived)
    return [crud.habit_with_stats(h) for h in habits]


@router.post("", response_model=HabitOut, status_code=201)
def create_habit(payload: HabitCreate, db: Session = Depends(get_db)):
    habit = crud.create_habit(db, payload)
    return crud.habit_with_stats(habit)


@router.get("/{habit_id}", response_model=HabitOut)
def read_habit(habit_id: uuid.UUID, db: Session = Depends(get_db)):
    habit = crud.get_habit(db, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return crud.habit_with_stats(habit)


@router.patch("/{habit_id}", response_model=HabitOut)
def patch_habit(habit_id: uuid.UUID, payload: HabitUpdate, db: Session = Depends(get_db)):
    habit = crud.get_habit(db, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    habit = crud.update_habit(db, habit, payload)
    return crud.habit_with_stats(habit)


@router.delete("/{habit_id}", status_code=204)
def remove_habit(habit_id: uuid.UUID, db: Session = Depends(get_db)):
    habit = crud.get_habit(db, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    crud.delete_habit(db, habit)
    return None


@router.post("/{habit_id}/logs", response_model=HabitLogOut, status_code=201)
def log_habit(habit_id: uuid.UUID, payload: LogCreate, db: Session = Depends(get_db)):
    habit = crud.get_habit(db, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    log = crud.upsert_log(db, habit, payload)
    return log


@router.delete("/{habit_id}/logs/{log_date}", status_code=204)
def unlog_habit(habit_id: uuid.UUID, log_date: str, db: Session = Depends(get_db)):
    from datetime import date as date_cls

    habit = crud.get_habit(db, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    parsed = date_cls.fromisoformat(log_date)
    deleted = crud.delete_log(db, habit, parsed)
    if not deleted:
        raise HTTPException(status_code=404, detail="Log not found")
    return None
