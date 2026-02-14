export default function StatsCards({ stats }) {
  const cards = [
    { label: 'Total Attempts', value: stats.total_attempts.toLocaleString(), color: '#ef4444' },
    { label: 'Unique IPs', value: stats.unique_ips.toLocaleString(), color: '#f97316' },
    { label: 'Top Username', value: stats.top_usernames[0]?.username || '—', color: '#6366f1' },
    { label: 'Top Password', value: stats.top_passwords[0]?.password || '—', color: '#8b5cf6' },
  ];
  return (
    <div className="stats-cards">
      {cards.map((c) => (
        <div key={c.label} className="stat-card">
          <span className="stat-value" style={{ color: c.color }}>{c.value}</span>
          <span className="stat-label">{c.label}</span>
        </div>
      ))}
    </div>
  );
}
