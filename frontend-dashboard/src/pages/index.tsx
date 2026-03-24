export default function DashboardHome() {
  const cards = [
    ["Projects", "3 active projects"],
    ["Auth success rate", "93.4% (24h)"],
    ["Risk flags", "7 open flags"],
    ["Workflow submissions", "19 pending review"],
  ];

  return (
    <main style={{ fontFamily: 'Inter, system-ui', padding: 32, background: '#f5f7fa', minHeight: '100vh' }}>
      <h1>Human-centered Voice Auth — Developer Dashboard</h1>
      <p>Security-first voice authentication platform with API keys, observability, and audit trail.</p>
      <section style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(220px, 1fr))', gap: 16, marginTop: 24 }}>
        {cards.map(([title, value]) => (
          <article key={title} style={{ background: 'white', borderRadius: 12, padding: 16, border: '1px solid #dde3ea' }}>
            <h3>{title}</h3>
            <strong>{value}</strong>
          </article>
        ))}
      </section>
      <section style={{ marginTop: 24 }}>
        <h2>Pages</h2>
        <ul>
          <li>Overview</li><li>Projects</li><li>API Keys</li><li>End Users</li><li>Auth Attempts</li><li>Workflow Submissions</li><li>Audit Logs</li><li>Settings</li>
        </ul>
      </section>
    </main>
  );
}
