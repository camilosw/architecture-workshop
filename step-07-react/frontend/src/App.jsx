import { useEffect, useState } from 'react'
import { API_URL } from './api.js'
import IncidentForm from './components/IncidentForm.jsx'
import IncidentList from './components/IncidentList.jsx'

export default function App() {
  // STATE: data that, when it changes, makes React draw the screen again.
  const [incidents, setIncidents] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  // Ask the API for the incidents.
  async function loadIncidents() {
    setLoading(true)
    setError(null)
    try {
      const response = await fetch(`${API_URL}/api/incidents`)
      if (!response.ok) throw new Error(`Server answered ${response.status}`)
      const data = await response.json()
      setIncidents(data)
    } catch (err) {
      setError(`Could not load incidents: ${err.message}`)
    } finally {
      setLoading(false)
    }
  }

  // EFFECT: run loadIncidents once, when the component appears on screen.
  // The empty list [] means "only the first time".
  useEffect(() => {
    loadIncidents()
  }, [])

  return (
    <>
      <h1>Incident Manager</h1>
      <IncidentForm onCreated={loadIncidents} />
      <h2>Incidents</h2>
      {loading && <p>Loading...</p>}
      {error && <p className="error">{error}</p>}
      {!loading && !error && <IncidentList incidents={incidents} />}
    </>
  )
}
