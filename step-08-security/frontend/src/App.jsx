import { useEffect, useState } from 'react'
import { apiFetch, deleteToken, getToken } from './api.js'
import IncidentForm from './components/IncidentForm.jsx'
import IncidentList from './components/IncidentList.jsx'
import LoginForm from './components/LoginForm.jsx'

export default function App() {
  const [user, setUser] = useState(null) // the logged-in user, or null
  const [incidents, setIncidents] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  // Ask the API who we are (only works with a valid token).
  async function loadUser() {
    if (!getToken()) {
      setLoading(false)
      return
    }
    const response = await apiFetch('/api/me')
    if (response.ok) {
      setUser(await response.json())
    } else {
      deleteToken() // the token expired or is invalid
      setLoading(false)
    }
  }

  async function loadIncidents() {
    setLoading(true)
    setError(null)
    try {
      const response = await apiFetch('/api/incidents')
      if (response.status === 401) return logout()
      if (!response.ok) throw new Error(`Server answered ${response.status}`)
      setIncidents(await response.json())
    } catch (err) {
      setError(`Could not load incidents: ${err.message}`)
    } finally {
      setLoading(false)
    }
  }

  function logout() {
    deleteToken()
    setUser(null)
    setIncidents([])
  }

  // When the app starts: check if we are already logged in.
  useEffect(() => {
    loadUser()
  }, [])

  // Every time "user" changes (login), load the incidents.
  useEffect(() => {
    if (user) loadIncidents()
  }, [user])

  if (!user) {
    return (
      <>
        <h1>Incident Manager</h1>
        {loading ? <p>Loading...</p> : <LoginForm onLogin={loadUser} />}
      </>
    )
  }

  const isAgent = user.role === 'agent'

  return (
    <>
      <h1>Incident Manager</h1>
      <p>
        Logged in as <strong>{user.email}</strong> ({user.role}){' '}
        <button onClick={logout}>Log out</button>
      </p>

      {/* Tenants report incidents. Agents manage them. */}
      {!isAgent && <IncidentForm onCreated={loadIncidents} />}

      <h2>{isAgent ? 'All incidents' : 'My incidents'}</h2>
      {loading && <p>Loading...</p>}
      {error && <p className="error">{error}</p>}
      {!loading && !error && (
        <IncidentList incidents={incidents} isAgent={isAgent} onChanged={loadIncidents} />
      )}
    </>
  )
}
