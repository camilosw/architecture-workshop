import { useState } from 'react'
import { API_URL, saveToken } from '../api.js'

// One form for both "log in" and "create account".
export default function LoginForm({ onLogin }) {
  const [mode, setMode] = useState('login') // "login" or "register"
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState(null)

  async function post(path) {
    return fetch(`${API_URL}${path}`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ email, password }),
    })
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setError(null)

    // 1. If we are registering, create the account first.
    if (mode === 'register') {
      const response = await post('/api/register')
      if (!response.ok) {
        const data = await response.json()
        setError(data.detail)
        return
      }
    }

    // 2. Log in: the API answers with a token.
    const response = await post('/api/login')
    const data = await response.json()
    if (!response.ok) {
      setError(data.detail)
      return
    }
    saveToken(data.access_token)
    onLogin()
  }

  return (
    <form onSubmit={handleSubmit}>
      <h2>{mode === 'login' ? 'Log in' : 'Create an account'}</h2>
      {error && <p className="error">{error}</p>}

      <label>
        Email
        <input type="email" value={email} onChange={(e) => setEmail(e.target.value)} />
      </label>
      <label>
        Password
        <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
      </label>

      <button type="submit">{mode === 'login' ? 'Log in' : 'Create account'}</button>

      <p>
        {mode === 'login' ? "Don't have an account? " : 'Already have an account? '}
        <button type="button" onClick={() => setMode(mode === 'login' ? 'register' : 'login')}>
          {mode === 'login' ? 'Create one' : 'Log in'}
        </button>
      </p>
    </form>
  )
}
