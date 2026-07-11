import { useEffect, useState } from "react";
import { api } from "./api.js";
import HabitCard from "./components/HabitCard.jsx";
import HabitForm from "./components/HabitForm.jsx";

const todayIso = () => new Date().toISOString().slice(0, 10);

export default function App() {
  const [habits, setHabits] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);
  const [formOpen, setFormOpen] = useState(false);
  const [editing, setEditing] = useState(null);

  const load = async () => {
    setLoading(true);
    try {
      const data = await api.listHabits();
      setHabits(data);
      setError(null);
    } catch (e) {
      setError("Couldn't reach the API. Is the backend running?");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
  }, []);

  const handleCreate = async (payload) => {
    await api.createHabit(payload);
    setFormOpen(false);
    load();
  };

  const handleUpdate = async (payload) => {
    await api.updateHabit(editing.id, payload);
    setEditing(null);
    load();
  };

  const handleDelete = async (habit) => {
    if (!confirm(`Delete "${habit.name}"? This removes all its history.`)) return;
    await api.deleteHabit(habit.id);
    load();
  };

  const handleToggleToday = async (habit, done) => {
    if (done) {
      await api.logHabit(habit.id, { log_date: todayIso(), completed: true });
    } else {
      await api.unlogHabit(habit.id, todayIso());
    }
    load();
  };

  const activeCount = habits.length;
  const avgStreak = activeCount
    ? Math.round(
        habits.reduce((s, h) => s + h.streak.current_streak, 0) / activeCount
      )
    : 0;

  return (
    <div className="min-h-screen bg-ink font-body">
      <header className="border-b border-border sticky top-0 bg-ink/90 backdrop-blur z-10">
        <div className="max-w-6xl mx-auto px-4 sm:px-6 py-5 flex items-center justify-between">
          <div>
            <h1 className="font-display text-xl sm:text-2xl font-bold text-text tracking-tight">
              Streakline
            </h1>
            <p className="text-xs text-muted mt-0.5">
              {activeCount} habit{activeCount === 1 ? "" : "s"} · avg streak {avgStreak}d
            </p>
          </div>
          <button
            onClick={() => setFormOpen(true)}
            className="bg-ember text-ink font-semibold text-sm px-4 py-2 rounded-lg hover:opacity-90 transition"
          >
            + New habit
          </button>
        </div>
      </header>

      <main className="max-w-6xl mx-auto px-4 sm:px-6 py-8">
        {loading && <p className="text-muted text-sm">Loading habits…</p>}

        {error && (
          <div className="bg-surface border border-red-500/30 text-red-300 text-sm rounded-lg p-4">
            {error}
          </div>
        )}

        {!loading && !error && habits.length === 0 && (
          <div className="text-center py-24">
            <p className="font-display text-lg text-text mb-2">No habits yet</p>
            <p className="text-sm text-muted mb-6">
              Add your first habit and start building a streak.
            </p>
            <button
              onClick={() => setFormOpen(true)}
              className="bg-ember text-ink font-semibold text-sm px-4 py-2 rounded-lg hover:opacity-90 transition"
            >
              + New habit
            </button>
          </div>
        )}

        {!loading && !error && habits.length > 0 && (
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
            {habits.map((h) => (
              <HabitCard
                key={h.id}
                habit={h}
                onToggleToday={handleToggleToday}
                onEdit={(habit) => setEditing(habit)}
                onDelete={handleDelete}
              />
            ))}
          </div>
        )}
      </main>

      {formOpen && (
        <HabitForm onSubmit={handleCreate} onClose={() => setFormOpen(false)} />
      )}
      {editing && (
        <HabitForm
          initial={editing}
          onSubmit={handleUpdate}
          onClose={() => setEditing(null)}
        />
      )}
    </div>
  );
}
