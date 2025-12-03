import axios from 'axios'
import toast from 'react-hot-toast'

const api = axios.create({
  baseURL: 'http://localhost:8000/api',
  timeout: 10000,
})

api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      toast.error('登录已过期，请重新登录')
      localStorage.removeItem('token')
      window.location.href = '/login'
    } else if (error.response?.status === 404) {
      toast.error('请求的资源不存在')
    } else if (error.response?.status >= 500) {
      toast.error('服务器错误，请稍后重试')
    } else {
      toast.error(error.response?.data?.detail || '请求失败')
    }
    return Promise.reject(error)
  }
)

export default api
