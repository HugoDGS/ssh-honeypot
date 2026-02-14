import { useState, useEffect } from 'react';
import axios from 'axios';
import StatsCards from './components/StatsCards';
import TopLists from './components/TopLists';
import AttemptsTable from './components/AttemptsTable';
import HourChart from './components/HourChart';
import './index.css';

export default function App() {
  const [stats, setStats] = useState(null);
  const [attempts, setAttempts] = useState([]);
  const [total, setTotal] = useState(0);

  const load = async () => {
    const [s, a] = await Promise.all([
      axios.get('/api/stats').then(r => r.data),
      axios.get('/api/attempts?limit=50').then(r => r.data),
    ]);
    setStats(s);
    setAttempts(a.attempts);
    setTotal(a.total);
  };

  useEffect(() => {
    load();
    const interval = setInterval(load, 10000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="app">
      <header className="app-header">
        <div>
          <h1>SSH Honeypot</h1>
          <p className="app-sub">Real-time intrusion attempt monitoring</p>
        </div>
        <div className="live-badge">● LIVE</div>
      </header>

      {stats && (
        <>
          <StatsCards stats={stats} />
          <HourChart data={stats.attempts_by_hour} />
          <div className="two-col">
            <TopLists title="Top Usernames" data={stats.top_usernames} field="username" />
            <TopLists title="Top Passwords" data={stats.top_passwords} field="password" />
          </div>
          <div className="two-col">
            <TopLists title="Top IPs" data={stats.top_ips} field="ip" sub="country" />
            <TopLists title="Top Countries" data={stats.top_countries} field="country" />
          </div>
        </>
      )}

      <AttemptsTable attempts={attempts} total={total} />
    </div>
  );
}
