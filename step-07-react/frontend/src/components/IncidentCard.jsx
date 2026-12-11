// Shows ONE incident. It only receives data and draws it.
export default function IncidentCard({ incident }) {
  const created = new Date(incident.created_at).toLocaleString()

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
    </div>
  )
}
