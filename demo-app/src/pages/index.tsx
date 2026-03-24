export default function DemoHome() {
  const flows = [
    'Welcome',
    'Enroll voice',
    'Standard voice login',
    'Quick login',
    'Conversational loan request',
    'Submission summary',
    'Developer playground',
  ];

  return (
    <main style={{ fontFamily: 'Inter, system-ui', margin: '0 auto', maxWidth: 860, padding: 24 }}>
      <h1>Voice Authentication Demo App</h1>
      <p>Investor-ready walkthrough of enrollment, login, and high-trust conversational submission.</p>
      <ol>
        {flows.map((item) => <li key={item}>{item}</li>)}
      </ol>
      <p><strong>UX notes:</strong> mic permission prompts, loading indicators, and non-sensitive failure copy are required in production UI components.</p>
    </main>
  );
}
