import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000/api'

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

apiClient.interceptors.request.use(config => {
  const token = localStorage.getItem('token')
  if (token) {
    config.headers.Authorization = `Bearer ${token}`
  }
  return config
})

export const foodAPI = {
  getList: () => apiClient.get('/foods').then(res => res.data),
  getDetail: (id) => apiClient.get(`/foods/${id}`).then(res => res.data)
}

export const userAPI = {
  register: (data) => apiClient.post('/register', data).then(res => res.data),
  login: (formData) => {
    const data = new URLSearchParams()
    data.append('username', formData.username)
    data.append('password', formData.password)
    return apiClient.post('/login', data, {
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' }
    }).then(res => res.data)
  },
  getMe: () => apiClient.get('/me').then(res => res.data),
  logout: () => {
    localStorage.removeItem('token')
  }
}

export const favoriteAPI = {
  add: (foodId) => apiClient.post(`/favorites/${foodId}`).then(res => res.data),
  remove: (foodId) => apiClient.delete(`/favorites/${foodId}`).then(res => res.data),
  getList: () => apiClient.get('/favorites').then(res => res.data)
}

export const reviewAPI = {
  create: (data) => apiClient.post('/reviews', data).then(res => res.data),
  getList: (foodId) => apiClient.get(`/reviews/${foodId}`).then(res => res.data)
}

export const authAPI = userAPI
