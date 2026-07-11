from datetime import date, timedelta

from app.streaks import compute_streaks


class FakeLog:
    def __init__(self, log_date, completed=True):
        self.log_date = log_date
        self.completed = completed


def test_no_logs_returns_zero_streak():
    result = compute_streaks([])
    assert result["current_streak"] == 0
    assert result["longest_streak"] == 0


def test_current_streak_counts_consecutive_days_ending_today():
    today = date(2026, 7, 11)
    logs = [
        FakeLog(today),
        FakeLog(today - timedelta(days=1)),
        FakeLog(today - timedelta(days=2)),
    ]
    result = compute_streaks(logs, today=today)
    assert result["current_streak"] == 3


def test_current_streak_tolerates_missing_today():
    today = date(2026, 7, 11)
    logs = [FakeLog(today - timedelta(days=1)), FakeLog(today - timedelta(days=2))]
    result = compute_streaks(logs, today=today)
    assert result["current_streak"] == 2


def test_streak_breaks_on_gap():
    today = date(2026, 7, 11)
    logs = [FakeLog(today), FakeLog(today - timedelta(days=2))]
    result = compute_streaks(logs, today=today)
    assert result["current_streak"] == 1


def test_longest_streak_tracks_best_run():
    today = date(2026, 7, 11)
    logs = [
        FakeLog(today - timedelta(days=10)),
        FakeLog(today - timedelta(days=9)),
        FakeLog(today - timedelta(days=8)),
        FakeLog(today - timedelta(days=7)),
        FakeLog(today),
    ]
    result = compute_streaks(logs, today=today)
    assert result["longest_streak"] == 4
    assert result["current_streak"] == 1
