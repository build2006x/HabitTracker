export default function ProgressBar({ value, color = "#5FBF9B" }) {
  const pct = Math.min(100, Math.max(0, value));
  return (
    <div className="w-full">
      <div className="flex items-center justify-between mb-1">
        <span className="text-xs text-muted font-body">30-day completion</span>
        <span className="text-xs font-mono text-text">{pct}%</span>
      </div>
      <div className="h-2 w-full rounded-full bg-surface2 overflow-hidden">
        <div
          className="h-full rounded-full transition-all duration-500"
          style={{ width: `${pct}%`, backgroundColor: color }}
        />
      </div>
    </div>
  );
}
