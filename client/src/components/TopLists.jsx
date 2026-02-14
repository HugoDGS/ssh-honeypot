export default function TopLists({ title, data, field, sub }) {
  const max = data[0]?.count || 1;
  return (
    <div className="card">
      <h2>{title}</h2>
      <div className="top-list">
        {data.map((item, i) => (
          <div key={i} className="top-row">
            <div className="top-info">
              <span className="top-rank">#{i + 1}</span>
              <span className="top-value">{item[field]}</span>
              {sub && item[sub] && <span className="top-sub">{item[sub]}</span>}
            </div>
            <div className="top-bar-wrap">
              <div className="top-bar" style={{ width: `${(item.count / max) * 100}%` }} />
            </div>
            <span className="top-count">{item.count}</span>
          </div>
        ))}
        {data.length === 0 && <p className="empty">No data yet</p>}
      </div>
    </div>
  );
}
