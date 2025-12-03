# 前端组件自动更新脚本
Write-Host "🎨 开始更新前端组件..." -ForegroundColor Green

# 1. 创建导航栏组件
Write-Host "📦 创建导航栏组件..." -ForegroundColor Yellow
New-Item -ItemType Directory -Force -Path "frontend\src\components" | Out-Null

@"
import React from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { userAPI } from '../api'

function Navbar({ user }) {
  const navigate = useNavigate()

  const handleLogout = () => {
    userAPI.logout()
    navigate('/login')
    window.location.reload()
  }

  return (
    <nav style={{
      background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
      padding: '15px 30px',
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center',
      boxShadow: '0 2px 10px rgba(0,0,0,0.1)'
    }}>
      <div style={{ display: 'flex', gap: '25px', alignItems: 'center' }}>
        <Link to="/foods" style={{
          color: 'white',
          textDecoration: 'none',
          fontSize: '20px',
          fontWeight: 'bold'
        }}>
          🍜 美食推荐
        </Link>
        <Link to="/foods" style={{
          color: 'white',
          textDecoration: 'none',
          fontSize: '16px',
          transition: 'opacity 0.3s'
        }}
        onMouseEnter={e => e.target.style.opacity = '0.8'}
        onMouseLeave={e => e.target.style.opacity = '1'}>
          美食列表
        </Link>
        <Link to="/favorites" style={{
          color: 'white',
          textDecoration: 'none',
          fontSize: '16px',
          transition: 'opacity 0.3s'
        }}
        onMouseEnter={e => e.target.style.opacity = '0.8'}
        onMouseLeave={e => e.target.style.opacity = '1'}>
          我的收藏
        </Link>
      </div>
      <div style={{ display: 'flex', gap: '15px', alignItems: 'center' }}>
        <span style={{ color: 'white', fontSize: '14px' }}>
          👤 {user?.username || '用户'}
        </span>
        <button
          onClick={handleLogout}
          style={{
            background: 'rgba(255,255,255,0.2)',
            border: '1px solid white',
            color: 'white',
            padding: '8px 20px',
            borderRadius: '20px',
            cursor: 'pointer',
            fontSize: '14px',
            transition: 'all 0.3s'
          }}
          onMouseEnter={e => {
            e.target.style.background = 'rgba(255,255,255,0.3)'
            e.target.style.transform = 'translateY(-2px)'
          }}
          onMouseLeave={e => {
            e.target.style.background = 'rgba(255,255,255,0.2)'
            e.target.style.transform = 'translateY(0)'
          }}
        >
          退出登录
        </button>
      </div>
    </nav>
  )
}

export default Navbar
"@ | Out-File -FilePath "frontend\src\components\Navbar.jsx" -Encoding UTF8

# 2. 更新美食列表页面
Write-Host "📝 更新美食列表页面..." -ForegroundColor Yellow
@"
import React, { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { foodAPI, favoriteAPI } from '../api'
import Navbar from '../components/Navbar'

function FoodList({ user }) {
  const [foods, setFoods] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadFoods()
  }, [])

  const loadFoods = async () => {
    try {
      const data = await foodAPI.getList()
      setFoods(data.foods)
    } catch (error) {
      alert('加载失败：' + error.message)
    } finally {
      setLoading(false)
    }
  }

  const handleFavorite = async (foodId, isFavorited) => {
    try {
      if (isFavorited) {
        await favoriteAPI.remove(foodId)
      } else {
        await favoriteAPI.add(foodId)
      }
      loadFoods()
    } catch (error) {
      alert(error.response?.data?.detail || '操作失败')
    }
  }

  if (loading) {
    return (
      <>
        <Navbar user={user} />
        <div style={{ textAlign: 'center', padding: '100px', fontSize: '18px' }}>
          加载中...
        </div>
      </>
    )
  }

  return (
    <>
      <Navbar user={user} />
      <div style={{ padding: '30px', maxWidth: '1200px', margin: '0 auto' }}>
        <h1 style={{ marginBottom: '30px', color: '#333' }}>美食推荐</h1>
        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))',
          gap: '25px'
        }}>
          {foods.map(food => (
            <div key={food.id} style={{
              border: '1px solid #e0e0e0',
              borderRadius: '12px',
              overflow: 'hidden',
              transition: 'all 0.3s',
              boxShadow: '0 2px 8px rgba(0,0,0,0.1)',
              cursor: 'pointer',
              position: 'relative'
            }}
            onMouseEnter={e => {
              e.currentTarget.style.transform = 'translateY(-5px)'
              e.currentTarget.style.boxShadow = '0 8px 20px rgba(0,0,0,0.15)'
            }}
            onMouseLeave={e => {
              e.currentTarget.style.transform = 'translateY(0)'
              e.currentTarget.style.boxShadow = '0 2px 8px rgba(0,0,0,0.1)'
            }}>
              <button
                onClick={(e) => {
                  e.preventDefault()
                  handleFavorite(food.id, food.is_favorited)
                }}
                style={{
                  position: 'absolute',
                  top: '10px',
                  right: '10px',
                  background: 'white',
                  border: 'none',
                  borderRadius: '50%',
                  width: '40px',
                  height: '40px',
                  fontSize: '20px',
                  cursor: 'pointer',
                  boxShadow: '0 2px 8px rgba(0,0,0,0.2)',
                  zIndex: 10,
                  transition: 'transform 0.2s'
                }}
                onMouseEnter={e => e.target.style.transform = 'scale(1.1)'}
                onMouseLeave={e => e.target.style.transform = 'scale(1)'}
              >
                {food.is_favorited ? '❤️' : '🤍'}
              </button>
              <Link to={`/food/${food.id}`} style={{ textDecoration: 'none', color: 'inherit' }}>
                <img
                  src={food.image}
                  alt={food.name}
                  style={{ width: '100%', height: '200px', objectFit: 'cover' }}
                />
                <div style={{ padding: '15px' }}>
                  <h3 style={{ margin: '0 0 10px 0', color: '#333' }}>{food.name}</h3>
                  <p style={{ color: '#666', fontSize: '14px', margin: '0 0 10px 0' }}>
                    {food.description}
                  </p>
                  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                    <span style={{ color: '#ff6b6b', fontWeight: 'bold', fontSize: '18px' }}>
                      ¥{food.price}
                    </span>
                    <span style={{ color: '#ffd700', fontSize: '16px' }}>
                      ⭐ {food.rating}
                    </span>
                  </div>
                </div>
              </Link>
            </div>
          ))}
        </div>
      </div>
    </>
  )
}

export default FoodList
"@ | Out-File -FilePath "frontend\src\pages\FoodList.jsx" -Encoding UTF8

# 3. 更新美食详情页面
Write-Host "📝 更新美食详情页面..." -ForegroundColor Yellow
@"
import React, { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { foodAPI, favoriteAPI, reviewAPI } from '../api'
import Navbar from '../components/Navbar'

function FoodDetail({ user }) {
  const { id } = useParams()
  const navigate = useNavigate()
  const [food, setFood] = useState(null)
  const [reviews, setReviews] = useState([])
  const [rating, setRating] = useState(5)
  const [comment, setComment] = useState('')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadData()
  }, [id])

  const loadData = async () => {
    try {
      const foodData = await foodAPI.getDetail(id)
      const reviewData = await reviewAPI.getList(id)
      setFood(foodData)
      setReviews(reviewData.reviews)
    } catch (error) {
      alert('加载失败：' + error.message)
    } finally {
      setLoading(false)
    }
  }

  const handleFavorite = async () => {
    try {
      if (food.is_favorited) {
        await favoriteAPI.remove(id)
      } else {
        await favoriteAPI.add(id)
      }
      loadData()
    } catch (error) {
      alert(error.response?.data?.detail || '操作失败')
    }
  }

  const handleSubmitReview = async (e) => {
    e.preventDefault()
    if (!comment.trim()) {
      alert('请填写评论内容')
      return
    }
    try {
      await reviewAPI.create({ food_id: parseInt(id), rating, comment })
      setComment('')
      setRating(5)
      loadData()
      alert('评论成功！')
    } catch (error) {
      alert('评论失败：' + error.message)
    }
  }

  if (loading) {
    return (
      <>
        <Navbar user={user} />
        <div style={{ textAlign: 'center', padding: '100px', fontSize: '18px' }}>
          加载中...
        </div>
      </>
    )
  }

  if (!food) {
    return (
      <>
        <Navbar user={user} />
        <div style={{ textAlign: 'center', padding: '100px' }}>未找到该美食</div>
      </>
    )
  }

  return (
    <>
      <Navbar user={user} />
      <div style={{ padding: '30px', maxWidth: '1000px', margin: '0 auto' }}>
        <button
          onClick={() => navigate('/foods')}
          style={{
            background: '#667eea',
            color: 'white',
            border: 'none',
            padding: '10px 20px',
            borderRadius: '8px',
            cursor: 'pointer',
            marginBottom: '20px',
            fontSize: '14px'
          }}
        >
          ← 返回列表
        </button>

        <div style={{
          background: 'white',
          borderRadius: '15px',
          overflow: 'hidden',
          boxShadow: '0 4px 15px rgba(0,0,0,0.1)'
        }}>
          <img
            src={food.image}
            alt={food.name}
            style={{ width: '100%', height: '400px', objectFit: 'cover' }}
          />
          <div style={{ padding: '30px' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <h1 style={{ margin: 0, color: '#333' }}>{food.name}</h1>
              <button
                onClick={handleFavorite}
                style={{
                  background: food.is_favorited ? '#ff6b6b' : '#e0e0e0',
                  color: 'white',
                  border: 'none',
                  padding: '12px 30px',
                  borderRadius: '25px',
                  cursor: 'pointer',
                  fontSize: '16px',
                  transition: 'all 0.3s'
                }}
              >
                {food.is_favorited ? '❤️ 已收藏' : '🤍 收藏'}
              </button>
            </div>
            <p style={{ color: '#666', fontSize: '18px', margin: '15px 0' }}>
              {food.description}
            </p>
            <div style={{ display: 'flex', gap: '30px', margin: '20px 0' }}>
              <span style={{ color: '#ff6b6b', fontSize: '28px', fontWeight: 'bold' }}>
                ¥{food.price}
              </span>
              <span style={{ color: '#ffd700', fontSize: '24px' }}>
                ⭐ {food.rating}
              </span>
              <span style={{
                background: '#667eea',
                color: 'white',
                padding: '5px 15px',
                borderRadius: '15px',
                fontSize: '14px'
              }}>
                {food.category}
              </span>
            </div>
          </div>
        </div>

        {/* 评论区 */}
        <div style={{ marginTop: '40px' }}>
          <h2 style={{ marginBottom: '20px' }}>用户评价</h2>
          
          {/* 发表评论 */}
          <form onSubmit={handleSubmitReview} style={{
            background: 'white',
            padding: '25px',
            borderRadius: '12px',
            marginBottom: '30px',
            boxShadow: '0 2px 10px rgba(0,0,0,0.05)'
          }}>
            <div style={{ marginBottom: '15px' }}>
              <label style={{ display: 'block', marginBottom: '8px', fontWeight: 'bold' }}>
                评分：
              </label>
              <select
                value={rating}
                onChange={(e) => setRating(parseFloat(e.target.value))}
                style={{
                  padding: '8px 12px',
                  borderRadius: '6px',
                  border: '1px solid #ddd',
                  fontSize: '14px'
                }}
              >
                <option value={5}>⭐⭐⭐⭐⭐ (5分)</option>
                <option value={4}>⭐⭐⭐⭐ (4分)</option>
                <option value={3}>⭐⭐⭐ (3分)</option>
                <option value={2}>⭐⭐ (2分)</option>
                <option value={1}>⭐ (1分)</option>
              </select>
            </div>
            <div style={{ marginBottom: '15px' }}>
              <label style={{ display: 'block', marginBottom: '8px', fontWeight: 'bold' }}>
                评论内容：
              </label>
              <textarea
                value={comment}
                onChange={(e) => setComment(e.target.value)}
                placeholder="分享你的用餐体验..."
                style={{
                  width: '100%',
                  minHeight: '100px',
                  padding: '12px',
                  borderRadius: '8px',
                  border: '1px solid #ddd',
                  fontSize: '14px',
                  resize: 'vertical'
                }}
              />
            </div>
            <button
              type="submit"
              style={{
                background: '#667eea',
                color: 'white',
                border: 'none',
                padding: '12px 30px',
                borderRadius: '8px',
                cursor: 'pointer',
                fontSize: '16px'
              }}
            >
              提交评论
            </button>
          </form>

          {/* 评论列表 */}
          <div>
            {reviews.length === 0 ? (
              <p style={{ color: '#999', textAlign: 'center', padding: '40px' }}>
                暂无评论，快来发表第一条评论吧！
              </p>
            ) : (
              reviews.map(review => (
                <div key={review.id} style={{
                  background: 'white',
                  padding: '20px',
                  borderRadius: '10px',
                  marginBottom: '15px',
                  boxShadow: '0 2px 8px rgba(0,0,0,0.05)'
                }}>
                  <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '10px' }}>
                    <strong style={{ color: '#333' }}>👤 {review.username}</strong>
                    <span style={{ color: '#ffd700' }}>⭐ {review.rating}</span>
                  </div>
                  <p style={{ color: '#666', margin: '10px 0' }}>{review.comment}</p>
                  <small style={{ color: '#999' }}>{review.created_at}</small>
                </div>
              ))
            )}
          </div>
        </div>
      </div>
    </>
  )
}

export default FoodDetail
"@ | Out-File -FilePath "frontend\src\pages\FoodDetail.jsx" -Encoding UTF8

# 4. 创建收藏页面
Write-Host "📝 创建收藏页面..." -ForegroundColor Yellow
@"
import React, { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import { favoriteAPI } from '../api'
import Navbar from '../components/Navbar'

function Favorites({ user }) {
  const [foods, setFoods] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadFavorites()
  }, [])

  const loadFavorites = async () => {
    try {
      const data = await favoriteAPI.getList()
      setFoods(data.foods)
    } catch (error) {
      alert('加载失败：' + error.message)
    } finally {
      setLoading(false)
    }
  }

  const handleRemove = async (foodId) => {
    try {
      await favoriteAPI.remove(foodId)
      loadFavorites()
    } catch (error) {
      alert('操作失败')
    }
  }

  if (loading) {
    return (
      <>
        <Navbar user={user} />
        <div style={{ textAlign: 'center', padding: '100px', fontSize: '18px' }}>
          加载中...
        </div>
      </>
    )
  }

  return (
    <>
      <Navbar user={user} />
      <div style={{ padding: '30px', maxWidth: '1200px', margin: '0 auto' }}>
        <h1 style={{ marginBottom: '30px', color: '#333' }}>我的收藏</h1>
        {foods.length === 0 ? (
          <div style={{ textAlign: 'center', padding: '80px', color: '#999' }}>
            <p style={{ fontSize: '18px', marginBottom: '20px' }}>还没有收藏任何美食</p>
            <Link to="/foods" style={{
              color: '#667eea',
              textDecoration: 'none',
              fontSize: '16px',
              borderBottom: '2px solid #667eea',
              paddingBottom: '2px'
            }}>
              去逛逛 →
            </Link>
          </div>
        ) : (
          <div style={{
            display: 'grid',
            gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))',
            gap: '25px'
          }}>
            {foods.map(food => (
              <div key={food.id} style={{
                border: '1px solid #e0e0e0',
                borderRadius: '12px',
                overflow: 'hidden',
                transition: 'all 0.3s',
                boxShadow: '0 2px 8px rgba(0,0,0,0.1)',
                position: 'relative'
              }}
              onMouseEnter={e => {
                e.currentTarget.style.transform = 'translateY(-5px)'
                e.currentTarget.style.boxShadow = '0 8px 20px rgba(0,0,0,0.15)'
              }}
              onMouseLeave={e => {
                e.currentTarget.style.transform = 'translateY(0)'
                e.currentTarget.style.boxShadow = '0 2px 8px rgba(0,0,0,0.1)'
              }}>
                <button
                  onClick={() => handleRemove(food.id)}
                  style={{
                    position: 'absolute',
                    top: '10px',
                    right: '10px',
                    background: '#ff6b6b',
                    border: 'none',
                    borderRadius: '50%',
                    width: '40px',
                    height: '40px',
                    fontSize: '20px',
                    cursor: 'pointer',
                    boxShadow: '0 2px 8px rgba(0,0,0,0.2)',
                    zIndex: 10
                  }}
                >
                  ❤️
                </button>
                <Link to={`/food/${food.id}`} style={{ textDecoration: 'none', color: 'inherit' }}>
                  <img
                    src={food.image}
                    alt={food.name}
                    style={{ width: '100%', height: '200px', objectFit: 'cover' }}
                  />
                  <div style={{ padding: '15px' }}>
                    <h3 style={{ margin: '0 0 10px 0', color: '#333' }}>{food.name}</h3>
                    <p style={{ color: '#666', fontSize: '14px', margin: '0 0 10px 0' }}>
                      {food.description}
                    </p>
                    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                      <span style={{ color: '#ff6b6b', fontWeight: 'bold', fontSize: '18px' }}>
                        ¥{food.price}
                      </span>
                      <span style={{ color: '#ffd700', fontSize: '16px' }}>
                        ⭐ {food.rating}
                      </span>
                    </div>
                  </div>
                </Link>
              </div>
            ))}
          </div>
        )}
      </div>
    </>
  )
}

export default Favorites
"@ | Out-File -FilePath "frontend\src\pages\Favorites.jsx" -Encoding UTF8

# 5. 更新 App.jsx
Write-Host "📝 更新 App.jsx..." -ForegroundColor Yellow
@"
import React, { useState, useEffect } from 'react'
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import Login from './pages/Login'
import Register from './pages/Register'
import FoodList from './pages/FoodList'
import FoodDetail from './pages/FoodDetail'
import Favorites from './pages/Favorites'
import { userAPI } from './api'

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(false)
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    checkAuth()
  }, [])

  const checkAuth = async () => {
    const token = localStorage.getItem('token')
    if (token) {
      try {
        const userData = await userAPI.getMe()
        setUser(userData)
        setIsAuthenticated(true)
      } catch (error) {
        localStorage.removeItem('token')
      }
    }
    setLoading(false)
  }

  if (loading) {
    return <div style={{ textAlign: 'center', padding: '100px' }}>加载中...</div>
  }

  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={
          isAuthenticated ? <Navigate to="/foods" /> : <Login onLogin={() => checkAuth()} />
        } />
        <Route path="/register" element={
          isAuthenticated ? <Navigate to="/foods" /> : <Register />
        } />
        <Route path="/foods" element={
          isAuthenticated ? <FoodList user={user} /> : <Navigate to="/login" />
        } />
        <Route path="/food/:id" element={
          isAuthenticated ? <FoodDetail user={user} /> : <Navigate to="/login" />
        } />
        <Route path="/favorites" element={
          isAuthenticated ? <Favorites user={user} /> : <Navigate to="/login" />
        } />
        <Route path="/" element={<Navigate to="/foods" />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App
"@ | Out-File -FilePath "frontend\src\App.jsx" -Encoding UTF8

Write-Host "✅ 前端组件更新完成！" -ForegroundColor Green