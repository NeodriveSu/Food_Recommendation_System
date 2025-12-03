import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import toast from 'react-hot-toast'
import api from '../api/axios'
import FoodImage from '../components/FoodImage'

export default function Recommend() {
  const [foods, setFoods] = useState([])
  const [loading, setLoading] = useState(true)
  const navigate = useNavigate()

  useEffect(() => {
    loadRecommend()
  }, [])

  const loadRecommend = async () => {
    try {
      setLoading(true)
      const { data } = await api.get('/foods/recommend')
      setFoods(data)
    } catch (err) {
      toast.error('加载推荐失败')
    } finally {
      setLoading(false)
    }
  }

  const addFavorite = async (e, foodId, foodName) => {
    e.stopPropagation()
    if (!localStorage.getItem('token')) {
      toast.error('请先登录')
      navigate('/login')
      return
    }
    try {
      await api.post(`/favorites/${foodId}`)
      toast.success(`已收藏《${foodName}》`)
    } catch (err) {}
  }

  return (
    <div style={{ padding: '2rem' }}>
      <div style={{ marginBottom: '2rem' }}>
        <h1 style={{ fontSize: '2rem', fontWeight: 'bold', marginBottom: '0.5rem' }}>🌟 为你推荐</h1>
        <p style={{ color: '#666' }}>
          {localStorage.getItem('token') ? '根据你的收藏为你推荐相似美食' : '热门美食推荐'}
        </p>
      </div>

      {loading ? (
        <div style={{ textAlign: 'center', padding: '4rem', color: '#999' }}>加载中...</div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', gap: '1.5rem' }}>
          {foods.map(food => (
            <div key={food.id} onClick={() => navigate(`/food/${food.id}`)}
              style={{ backgroundColor: 'white', borderRadius: '8px', boxShadow: '0 2px 8px rgba(0,0,0,0.1)',
                overflow: 'hidden', cursor: 'pointer', transition: 'transform 0.2s', position: 'relative' }}
              onMouseEnter={(e) => e.currentTarget.style.transform = 'scale(1.02)'}
              onMouseLeave={(e) => e.currentTarget.style.transform = 'scale(1)'}>
              <div style={{ position: 'absolute', top: '10px', left: '10px',
                background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)', color: 'white',
                padding: '4px 12px', borderRadius: '12px', fontSize: '0.75rem', fontWeight: 'bold', zIndex: 1 }}>
                推荐
              </div>
              <FoodImage src={food.image} alt={food.name} style={{ width: '100%', height: '200px', objectFit: 'cover' }} />
              <div style={{ padding: '1rem' }}>
                <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
                  <h3 style={{ fontSize: '1.25rem', fontWeight: 'bold' }}>{food.name}</h3>
                  <button onClick={(e) => addFavorite(e, food.id, food.name)}
                    style={{ fontSize: '1.5rem', background: 'none', border: 'none', cursor: 'pointer',
                      filter: 'grayscale(100%)', transition: 'filter 0.2s' }}
                    onMouseEnter={(e) => e.target.style.filter = 'grayscale(0%)'}
                    onMouseLeave={(e) => e.target.style.filter = 'grayscale(100%)'}>🤍</button>
                </div>
                <p style={{ color: '#666', marginBottom: '0.75rem', fontSize: '0.9rem' }}>{food.description}</p>
                <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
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
