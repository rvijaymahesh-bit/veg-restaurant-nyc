import axios from 'axios'

const http = axios.create({ baseURL: import.meta.env.VITE_API_URL || 'http://localhost:8101/api' })

// Filters set to 'all' are left out of the query string.
const get = async (path, filters = {}) => {
  const params = Object.fromEntries(Object.entries(filters).filter(([, v]) => v !== 'all'))
  return (await http.get(path, { params })).data
}

export const api = {
  brief: () => get('/brief'),
  generate: async (idea) => (await http.post('/generate', { idea })).data,
  reset: async () => (await http.post('/reset', {})).data,
  menuSummary: () => get('/menu/summary'),
  trace: () => get('/trace'),
  market: () => get('/market'),
  menu: (filters) => get('/menu', filters),
  design: () => get('/design'),
  marketing: () => get('/marketing'),
  finance: (filters) => get('/finance', filters),
}
