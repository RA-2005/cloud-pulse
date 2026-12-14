import { useEffect, useState } from 'react'
import { fetchHealth, type HealthResponse } from './api/health'

type State =
  | { kind: 'loading' }
  | { kind: 'ok'; health: HealthResponse }
  | { kind: 'error'; message: string }

export default function App() {
  const [state, setState] = useState<State>({ kind: 'loading' })

  useEffect(() => {
    // Run once on page load. Phase 3 replaces this with TanStack Query.
    fetchHealth()
      .then((health) => setState({ kind: 'ok', health }))
      .catch((error: Error) => setState({ kind: 'error', message: error.message }))
  }, [])

  return (
    <main style={{ fontFamily: 'system-ui, sans-serif', padding: '2rem' }}>
      <h1>CloudPulse</h1>
      {state.kind === 'loading' && <p>Checking API…</p>}
      {state.kind === 'ok' && (
        <>
          <p>API healthy</p>
          <p>Database: {state.health.database}</p>
        </>
      )}
      {state.kind === 'error' && <p>API unreachable: {state.message}</p>}
    </main>
  )
}
