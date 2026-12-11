import { apiFetch } from '../api.js'

const STATUSES = ['received', 'in_progress', 'resolved']

// Shows ONE incident. Agents also see buttons to manage it.
export default function IncidentCard({ incident, isAgent, onChanged }) {
  const created = new Date(incident.created_at).toLocaleString()

  async function changeStatus(newStatus) {
    await apiFetch(`/api/incidents/${incident.id}`, {
      method: 'PUT',
      body: JSON.stringify({ status: newStatus }),
    })
    onChanged()
  }

  async function remove() {
    if (!window.confirm(`Delete incident #${incident.id}?`)) return
    await apiFetch(`/api/incidents/${incident.id}`, { method: 'DELETE' })
    onChanged()
  }

  return (
    <div className="card">
      <h3>
        #{incident.id} {incident.title}
      </h3>
      <p>{incident.description}</p>
      <p>
        Status: <span className="status">{incident.status}</span> · Priority: {incident.priority} ·{' '}
        {created}
      </p>

      {isAgent && (
        <div>
          <select value={incident.status} onChange={(e) => changeStatus(e.target.value)}>
            {STATUSES.map((status) => (
              <option key={status} value={status}>
                {status}
              </option>
            ))}
          </select>{' '}
          <button onClick={remove}>Delete</button>
        </div>
      )}
    </div>
  )
}
