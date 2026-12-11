// Address of our FastAPI backend.
export const API_URL = 'http://localhost:8000'

// --- The login token is kept in the browser's localStorage ---
// (it survives a page reload, and is deleted on logout)

export function getToken() {
  return localStorage.getItem('token')
}

export function saveToken(token) {
  localStorage.setItem('token', token)
}

export function deleteToken() {
  localStorage.removeItem('token')
}

// Like fetch(), but it adds the token to every request:
//   Authorization: Bearer <token>
export function apiFetch(path, options = {}) {
  return fetch(`${API_URL}${path}`, {
    ...options,
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${getToken()}`,
      ...options.headers,
    },
  })
}
