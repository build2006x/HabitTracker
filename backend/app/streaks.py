from datetime import date, timedelta
from typing import List

from app.models import HabitLog


def _completed_date_set(logs: List[HabitLog]) -> set:
    return {log.log_date for log in logs if log.completed}


def compute_streaks(logs: List[HabitLog], today: date | None = None) -> dict:
    """
    Computes current streak, longest streak, 30-day completion rate,
    and total completions from a habit's logs. A streak is a run of
    consecutive calendar days with a completed log, anchored at today
    (or yesterday, so a not-yet-logged today doesn't break the streak).
    """
    today = today or date.today()
    completed_days = _completed_date_set(logs)

    if not completed_days:
        return {
            "current_streak": 0,
            "longest_streak": 0,
            "completion_rate_30d": 0.0,
            "total_completions": 0,
        }

    # Current streak: walk backwards from today. If today isn't logged yet,
    # start counting from yesterday so the streak isn't prematurely broken.
    cursor = today if today in completed_days else today - timedelta(days=1)
    current_streak = 0
    while cursor in completed_days:
        current_streak += 1
        cursor -= timedelta(days=1)

    # Longest streak: scan the full sorted set of completed days.
    sorted_days = sorted(completed_days)
    longest_streak = 1
    run = 1
    for prev, curr in zip(sorted_days, sorted_days[1:]):
        if (curr - prev).days == 1:
            run += 1
        else:
            run = 1
        longest_streak = max(longest_streak, run)

    # 30-day completion rate
    window_start = today - timedelta(days=29)
    days_in_window = [window_start + timedelta(days=i) for i in range(30)]
    hits = sum(1 for d in days_in_window if d in completed_days)
    completion_rate_30d = round((hits / 30) * 100, 1)

    return {
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "completion_rate_30d": completion_rate_30d,
        "total_completions": len(completed_days),
    }
