import { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [status, setStatus] = useState<string>('Loading...')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Check health endpoint
    fetch('/api/health')
      .then(res => res.json())
      .then(data => {
        setStatus(`API Status: ${data.status}`)
        setLoading(false)
      })
      .catch(() => {
        setStatus('API is not reachable')
        setLoading(false)
      })
  }, [])

  return (
    <div className='app'>
      <header>
        <h1>🎫 Ticket Boy</h1>
        <p>A practical ticketing system</p>
      </header>
      
      <main>
        <section className='status'>
          <h2>System Status</h2>
          {loading ? (
            <p>Checking connection...</p>
          ) : (
            <p>{status}</p>
          )}
        </section>

        <section className='features'>
          <h2>Features (Coming Soon)</h2>
          <ul>
            <li>Ticket Management</li>
            <li>User Management & RBAC</li>
            <li>Automation & Workflows</li>
            <li>Analytics & Reporting</li>
            <li>Collaboration Tools</li>
          </ul>
        </section>

        <section className='tech-stack'>
          <h2>Tech Stack</h2>
          <ul>
            <li><strong>Frontend:</strong> React 18 + TypeScript</li>
            <li><strong>Backend:</strong> FastAPI + Python</li>
            <li><strong>Database:</strong> PostgreSQL</li>
            <li><strong>Cache:</strong> Redis</li>
          </ul>
        </section>
      </main>

      <footer>
        <p>&copy; 2024 Ticket Boy. Early Development Phase.</p>
      </footer>
    </div>
  )
}

export default App
