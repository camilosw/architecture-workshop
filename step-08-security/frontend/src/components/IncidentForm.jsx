import { useEffect, useState } from 'react'
import { apiFetch } from '../api.js'

// A CONTROLLED form: every input shows a value from the state, and every
// keystroke updates the state. React is always in charge of the values.
export default function IncidentForm({ onCreated }) {
  const [properties, setProperties] = useState([])
  const [propertyId, setPropertyId] = useState('')
  const [title, setTitle] = useState('')
  const [description, setDescription] = useState('')
  const [priority, setPriority] = useState('normal')
  const [error, setError] = useState(null)
  const [sending, setSending] = useState(false)

  // Load the properties for the dropdown.
  useEffect(() => {
    apiFetch('/api/properties')
      .then((response) => response.json())
      .then((data) => {
        setProperties(data)
        if (data.length > 0) setPropertyId(data[0].id)
      })
      .catch(() => setError('Could not load properties'))
  }, [])

  async function handleSubmit(event) {
    event.preventDefault() // don't reload the page (the default behaviour of a form)
    setSending(true)
    setError(null)

    // apiFetch adds the token, so the backend knows WHO is reporting.
    const response = await apiFetch('/api/incidents', {
      method: 'POST',
      body: JSON.stringify({
        property_id: Number(propertyId),
        title,
        description,
        priority,
      }),
    })

    setSending(false)
    if (!response.ok) {
      // The service's validation message arrives in "detail".
      const data = await response.json()
      setError(typeof data.detail === 'string' ? data.detail : 'Please check the form.')
      return
    }

    // Success: clear the form and tell the parent to reload the list.
    setTitle('')
    setDescription('')
    setPriority('normal')
    onCreated()
  }

  return (
    <form onSubmit={handleSubmit}>
      <h2>Report an incident</h2>
      {error && <p className="error">{error}</p>}

      <label>
        Property
        <select value={propertyId} onChange={(e) => setPropertyId(e.target.value)}>
          {properties.map((property) => (
            <option key={property.id} value={property.id}>
              {property.address}
            </option>
          ))}
        </select>
      </label>

      <label>
        Title
        <input value={title} onChange={(e) => setTitle(e.target.value)} />
      </label>

      <label>
        Description
        <textarea rows="3" value={description} onChange={(e) => setDescription(e.target.value)} />
      </label>

      <label>
        Priority
        <select value={priority} onChange={(e) => setPriority(e.target.value)}>
          <option value="low">low</option>
          <option value="normal">normal</option>
          <option value="high">high</option>
        </select>
      </label>

      <button type="submit" disabled={sending}>
        {sending ? 'Sending...' : 'Send'}
      </button>
    </form>
  )
}
