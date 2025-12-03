import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import axios from 'axios'

export default function FoodDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [food, setFood] = useState(null)
  const [comment, setComment] = useState('')
  const [isFavorite, setIsFavorite] = useState(false)
  const token = localStorage.getItem('token')

  useEffect(() => {
    loadFood()
    if (token) checkFavorite()
  }, [id])

  const loadFood = async () => {
    try {
      const res = await axios.get(`http://localhost:8000/api/foods/${id}`)
      setFood(res.data)
    } catch (err) {
      alert('加载失败')
      navigate('/foods')
    }
  }

  const checkFavorite = async () => {
    try {
      const res = await axios.get('http://localhost:8000/api/favorites', {
        headers: { Authorization: token }
      })
      setIsFavorite(res.data.some(f => f.food_id === id))
    } catch (err) {
      console.log('检查收藏失败')
    }
  }

  const toggleFavorite = async () => {
    if (!token) {
      alert('请先登录')
      navigate('/login')
      return
    }
    try {
      if (isFavorite) {
        await axios.delete(`http://localhost:8000/api/favorites/${id}`, {
          headers: { Authorization: token }
        })
        setIsFavorite(false)
      } else {
        await axios.post('http://localhost:8000/api/favorites',
          { food_id: id },
          { headers: { Authorization: token } }
        )
        setIsFavorite(true)
      }
    } catch (err) {
      alert('操作失败')
    }
  }

  const submitComment = async () => {
    if (!token) {
      alert('请先登录')
      navigate('/login')
      return
    }
    if (!comment.trim()) {
      alert('请输入评论')
      return
    }
    try {
      await axios.post('http://localhost:8000/api/comments',
        { food_id: id, content: comment },
        { headers: { Authorization: token } }
      )
      alert('评论成功')
      setComment('')
      loadFood()
    } catch (err) {
      alert('评论失败')
    }
  }

  if (!food) return <div style={{ padding: '2rem' }}>加载中...</div>

  return (
    <div style={{ maxWidth: '1200px', margin: '0 auto', padding: '2rem' }}>
      <button 
        onClick={() => navigate('/foods')}
        style={{
          marginBottom: '1.5rem',
          padding: '0.5rem 1rem',
          background: '#6366f1',
          color: 'white',
          border: 'none',
          borderRadius: '6px',
          cursor: 'pointer'
        }}
      >
        ← 返回列表
      </button>

      <div style={{ 
        background: 'white', 
        borderRadius: '12px', 
        boxShadow: '0 4px 16px rgba(0,0,0,0.1)',
        overflow: 'hidden'
      }}>
        {/* 顶部图片和信息区 */}
        <div style={{ position: 'relative' }}>
          <img 
            src={`https://via.placeholder.com/1200x400/6366f1/ffffff?text=${encodeURIComponent(food.name)}`}
            alt={food.name}
            style={{ width: '100%', height: '400px', objectFit: 'cover' }}
          />
          <button
            onClick={toggleFavorite}
            style={{
              position: 'absolute',
              top: '1rem',
              right: '1rem',
              fontSize: '2rem',
              background: 'rgba(255,255,255,0.9)',
              border: 'none',
              borderRadius: '50%',
              width: '60px',
              height: '60px',
              cursor: 'pointer',
              boxShadow: '0 2px 8px rgba(0,0,0,0.2)'
            }}
          >
            {isFavorite ? '❤️' : '🤍'}
          </button>
        </div>

        <div style={{ padding: '2rem' }}>
          {/* 标题和基本信息 */}
          <div style={{ borderBottom: '2px solid #f3f4f6', paddingBottom: '1.5rem', marginBottom: '1.5rem' }}>
            <h1 style={{ fontSize: '2.5rem', fontWeight: 'bold', marginBottom: '1rem' }}>
              {food.name}
            </h1>
            <p style={{ color: '#666', fontSize: '1.1rem', lineHeight: '1.8' }}>
              {food.description}
            </p>
          </div>

          {/* 价格、评分、分类 */}
          <div style={{ 
            display: 'flex', 
            gap: '2rem', 
            marginBottom: '2rem',
            flexWrap: 'wrap'
          }}>
            <div style={{
              background: '#fef2f2',
              padding: '1rem 1.5rem',
              borderRadius: '8px',
              display: 'flex',
              alignItems: 'center',
              gap: '0.5rem'
            }}>
              <span style={{ fontSize: '1rem', color: '#666' }}>价格</span>
              <span style={{ fontSize: '2rem', fontWeight: 'bold', color: '#ef4444' }}>
                ¥{food.price}
              </span>
            </div>

            <div style={{
              background: '#fefce8',
              padding: '1rem 1.5rem',
              borderRadius: '8px',
              display: 'flex',
              alignItems: 'center',
              gap: '0.5rem'
            }}>
              <span style={{ fontSize: '1rem', color: '#666' }}>评分</span>
              <span style={{ fontSize: '1.5rem', fontWeight: 'bold', color: '#fbbf24' }}>
                ⭐ {food.rating}
              </span>
            </div>

            <div style={{
              background: '#eff6ff',
              padding: '1rem 1.5rem',
              borderRadius: '8px',
              display: 'flex',
              alignItems: 'center',
              gap: '0.5rem'
            }}>
              <span style={{ fontSize: '1rem', color: '#666' }}>分类</span>
              <span style={{ fontSize: '1.2rem', fontWeight: 'bold', color: '#3b82f6' }}>
                {food.category}
              </span>
            </div>
          </div>

          {/* 评论区 */}
          <div style={{ borderTop: '2px solid #f3f4f6', paddingTop: '2rem' }}>
            <h2 style={{ fontSize: '1.8rem', fontWeight: 'bold', marginBottom: '1.5rem' }}>
              💬 评论区
            </h2>

            {/* 评论输入 */}
            <div style={{ marginBottom: '2rem' }}>
              <textarea
                value={comment}
                onChange={(e) => setComment(e.target.value)}
                placeholder="写下你的评价..."
                style={{
                  width: '100%',
                  minHeight: '100px',
                  padding: '1rem',
                  border: '2px solid #e5e7eb',
                  borderRadius: '8px',
                  fontSize: '1rem',
                  resize: 'vertical',
                  marginBottom: '1rem'
                }}
              />
              <button
                onClick={submitComment}
                style={{
                  padding: '0.75rem 2rem',
                  background: '#6366f1',
                  color: 'white',
                  border: 'none',
                  borderRadius: '6px',
                  fontSize: '1rem',
                  cursor: 'pointer',
                  fontWeight: 'bold'
                }}
              >
                发表评论
              </button>
            </div>

            {/* 评论列表 */}
            {food.comments && food.comments.length > 0 ? (
              <div style={{ display: 'flex', flexDirection: 'column', gap: '1rem' }}>
                {food.comments.map((c, idx) => (
                  <div 
                    key={c.id || idx}
                    style={{
                      background: '#f9fafb',
                      padding: '1.5rem',
                      borderRadius: '8px',
                      borderLeft: '4px solid #6366f1'
                    }}
                  >
                    <div style={{ display: 'flex', alignItems: 'center', marginBottom: '0.5rem' }}>
                      <span style={{ 
                        background: '#6366f1', 
                        color: 'white', 
                        padding: '0.25rem 0.75rem',
                        borderRadius: '4px',
                        fontSize: '0.9rem'
                      }}>
                        用户{c.user_id}
                      </span>
                    </div>
                    <p style={{ fontSize: '1rem', lineHeight: '1.6' }}>{c.content}</p>
                  </div>
                ))}
              </div>
            ) : (
              <p style={{ color: '#999', textAlign: 'center', padding: '2rem' }}>
                暂无评论，快来发表第一条评论吧！
              </p>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}
