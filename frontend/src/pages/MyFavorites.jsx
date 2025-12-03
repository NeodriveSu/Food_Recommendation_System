import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import toast from 'react-hot-toast'
import api from '../api/axios'
import FoodImage from '../components/FoodImage'

export default function MyFavorites() {
  const [foods, setFoods] = useState([])
  const [loading, setLoading] = useState(true)
  const navigate = useNavigate()
  const token = localStorage.getItem('token')

  useEffect(() => {
    if (!token) {
      toast.error('请先登录')
      navigate('/login')
      return
    }
    loadFavorites()
  }, [])

  const loadFavorites = async () => {
    try {
      setLoading(true)
      const { data } = await api.get('/favorites')
      setFoods(data)
      if (data.length === 0) {
        toast('暂无收藏，快去收藏美食吧！', { icon: '💡' })
      }
    } catch (err) {
      console.error('加载失败', err)
    } finally {
      setLoading(false)
    }
  }

  const removeFavorite = async (e, foodId, foodName) => {
    e.stopPropagation()
    try {
      await api.delete(`/favorites/${foodId}`)
      setFoods(foods.filter(f => f.id !== foodId))
      toast.success(`已取消收藏《${foodName}》`)
    } catch (err) {}
  }

  return (
    <div style={{ padding: '2rem' }}>
      <h1 style={{ fontSize: '2rem', fontWeight: 'bold', marginBottom: '2rem' }}>
        ❤️ 我的收藏
      </h1>

      {loading ? (
        <div style={{ textAlign: 'center', padding: '4rem', color: '#999' }}>加载中...</div>
      ) : foods.length === 0 ? (
        <div style={{ textAlign: 'center', padding: '4rem', color: '#999', fontSize: '1.2rem' }}>
          暂无收藏，快去收藏你喜欢的美食吧！
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '1.5rem' }}>
          {foods.map(food => (
            <div key={food.id} onClick={() => navigate(`/food/${food.id}`)}
              style={{ backgroundColor: 'white', borderRadius: '8px', boxShadow: '0 2px 8px rgba(0,0,0,0.1)',
                overflow: 'hidden', cursor: 'pointer', transition: 'transform 0.2s' }}
              onMouseEnter={(e) => e.currentTarget.style.transform = 'scale(1.02)'}
              onMouseLeave={(e) => e.currentTarget.style.transform = 'scale(1)'}>
              <FoodImage src={food.image} alt={food.name} style={{ width: '100%', height: '200px', objectFit: 'cover' }} />
              <div style={{ padding: '1rem' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                  <h3 style={{ fontSize: '1.25rem', fontWeight: 'bold' }}>{food.name}</h3>
                  <button onClick={(e) => removeFavorite(e, food.id, food.name)}
                    style={{ fontSize: '1.5rem', background: 'none', border: 'none', cursor: 'pointer' }}>❤️</button>
                </div>
                <p style={{ color: '#666', marginBottom: '0.75rem', fontSize: '0.9rem' }}>{food.description}</p>
                <div style={{ display: 'flex', justifyContent: 'space-between' }}>
                  <span style={{ color: '#ef4444', fontWeight: 'bold', fontSize: '1.1rem' }}>¥{food.price}</span>
                  <span style={{ color: '#fbbf24' }}>⭐ {food.rating}</span>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
