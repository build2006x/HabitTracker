import ProgressBar from "./ProgressBar.jsx";
import StreakBadge from "./StreakBadge.jsx";

const todayIso = () => new Date().toISOString().slice(0, 10);

export default function HabitCard({ habit, onToggleToday, onEdit, onDelete }) {
  const loggedToday = habit.recent_logs.some(
    (l) => l.log_date === todayIso() && l.completed
  );

  return (
    <div
      className="bg-surface border border-border rounded-xl p-5 flex flex-col gap-4 transition hover:border-ember/40"
      style={{ borderLeftColor: habit.color, borderLeftWidth: 3 }}
    >
      <div className="flex items-start justify-between">
        <div>
          <h3 className="font-display font-semibold text-text text-base">{habit.name}</h3>
          {habit.description && (
            <p className="text-xs text-muted mt-1 line-clamp-2">{habit.description}</p>
          )}
          <span className="inline-block mt-2 text-[10px] uppercase tracking-wide text-muted bg-surface2 px-2 py-0.5 rounded-full">
            {habit.frequency}
          </span>
        </div>
        <div className="flex gap-2">
          <button
            onClick={() => onEdit(habit)}
            className="text-muted hover:text-text text-xs"
            title="Edit"
          >
            ✎
          </button>
          <button
            onClick={() => onDelete(habit)}
            className="text-muted hover:text-red-400 text-xs"
            title="Delete"
          >
            ✕
          </button>
        </div>
      </div>

      <StreakBadge
        currentStreak={habit.streak.current_streak}
        longestStreak={habit.streak.longest_streak}
        recentLogs={habit.recent_logs}
        color={habit.color}
      />

      <ProgressBar value={habit.streak.completion_rate_30d} color={habit.color} />

      <button
        onClick={() => onToggleToday(habit, !loggedToday)}
        className={`w-full py-2 rounded-lg text-sm font-semibold transition ${
          loggedToday
            ? "bg-mint/20 text-mint border border-mint/40"
            : "bg-ember text-ink hover:opacity-90"
        }`}
      >
        {loggedToday ? "✓ Done today" : "Mark today done"}
      </button>
    </div>
  );
}
