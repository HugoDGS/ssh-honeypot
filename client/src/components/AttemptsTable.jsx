export default function AttemptsTable({ attempts, total }) {
  return (
    <div className="card">
      <h2>Recent attempts <span className="badge">{total.toLocaleString()} total</span></h2>
      <div className="table-wrap">
        <table className="attempts-table">
          <thead>
            <tr>
              <th>Time</th><th>IP</th><th>Location</th><th>Username</th><th>Password</th>
            </tr>
          </thead>
          <tbody>
            {attempts.map((a) => (
              <tr key={a.id}>
                <td className="mono">{a.attempted_at?.replace('T', ' ').replace('Z', '')}</td>
                <td className="mono danger">{a.ip}</td>
                <td>{[a.city, a.country].filter(Boolean).join(', ') || '—'}</td>
                <td className="mono">{a.username}</td>
                <td className="mono">{a.password}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {attempts.length === 0 && <p className="empty">No attempts recorded yet. Start the honeypot server to capture connections.</p>}
      </div>
    </div>
  );
}
