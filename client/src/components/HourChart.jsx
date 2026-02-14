export default function HourChart({ data }) {
  const max = Math.max(...data.map(d => d.count), 1);
  const hours = Array.from({ length: 24 }, (_, i) => {
    const h = String(i).padStart(2, '0');
    const found = data.find(d => d.hour === h);
    return { hour: h, count: found?.count || 0 };
  });

  return (
    <div className="card">
      <h2>Attempts by hour (UTC)</h2>
      <div className="hour-chart">
        {hours.map(({ hour, count }) => (
          <div key={hour} className="hour-col" title={`${hour}:00 — ${count} attempts`}>
            <div className="hour-bar" style={{ height: `${(count / max) * 100}%` }} />
            {parseInt(hour) % 6 === 0 && <span className="hour-label">{hour}h</span>}
          </div>
        ))}
      </div>
    </div>
  );
}
