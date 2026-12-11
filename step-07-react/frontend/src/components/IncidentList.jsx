import IncidentCard from './IncidentCard.jsx'

// Receives the list of incidents as a "prop" and draws one card per incident.
export default function IncidentList({ incidents }) {
  if (incidents.length === 0) {
    return <p>No incidents yet.</p>
  }

  return (
    <div>
      {incidents.map((incident) => (
        // "key" helps React know which card is which.
        <IncidentCard key={incident.id} incident={incident} />
      ))}
    </div>
  )
}
