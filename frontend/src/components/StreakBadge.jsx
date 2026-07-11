const FlameIcon = ({ active, color }) => (
  <svg
    viewBox="0 0 24 24"
    width="16"
    height="16"
    fill={active ? color : "#2E333D"}
    className={active ? "flame-active" : ""}
  >
    <path d="M12 2c1 3-2 4-2 7a4 4 0 108 0c0-1.5-.7-2.3-1.3-3.1.6 2.4-.7 3.1-1.2 3.1-.8 0-1-.7-.7-1.6.6-1.8-.3-4-2.8-5.4zM8.2 13.5A5.8 5.8 0 0012 22a5.8 5.8 0 003.8-8.5c-.6 2-2.1 3-3.8 3s-3.2-1-3.8-3z" />
  </svg>
);

export default function StreakBadge({ currentStreak, longestStreak, recentLogs, color }) {
  // build last 7 days (oldest -> newest) as completed booleans
  const today = new Date();
  const days = Array.from({ length: 7 }).map((_, i) => {
    const d = new Date(today);
    d.setDate(today.getDate() - (6 - i));
    const iso = d.toISOString().slice(0, 10);
    const log = recentLogs.find((l) => l.log_date === iso);
    return { iso, completed: !!log?.completed };
  });

  return (
    <div className="flex items-center justify-between gap-4">
      <div className="flex items-baseline gap-2">
        <span className="font-mono text-2xl font-bold text-ember">{currentStreak}</span>
        <span className="text-xs text-muted uppercase tracking-wide">day streak</span>
      </div>
      <div className="flex gap-1">
        {days.map((d) => (
          <FlameIcon key={d.iso} active={d.completed} color={color} />
        ))}
      </div>
      <span className="text-xs font-mono text-muted">best {longestStreak}</span>
    </div>
  );
}
