import { useState, useEffect } from 'react'

export default function SearchBar({ onSearch }) {
  const [keyword, setKeyword] = useState('')
  const [category, setCategory] = useState('')
  const [minPrice, setMinPrice] = useState('')
  const [maxPrice, setMaxPrice] = useState('')
  const [minRating, setMinRating] = useState('')
  const [sortBy, setSortBy] = useState('rating')
  const [categories, setCategories] = useState([])

  useEffect(() => {
    // 获取所有分类
    fetch('http://localhost:8000/api/categories')
      .then(res => res.json())
      .then(data => setCategories(data))
  }, [])

  const handleSearch = () => {
    onSearch({
      keyword,
      category,
      min_price: minPrice ? parseFloat(minPrice) : null,
      max_price: maxPrice ? parseFloat(maxPrice) : null,
      min_rating: minRating ? parseFloat(minRating) : null,
      sort_by: sortBy
    })
  }

  const handleReset = () => {
    setKeyword('')
    setCategory('')
    setMinPrice('')
    setMaxPrice('')
    setMinRating('')
    setSortBy('rating')
    onSearch({})
  }

  return (
    <div style={{
      background: 'white',
      padding: '1.5rem',
      borderRadius: '12px',
      boxShadow: '0 2px 8px rgba(0,0,0,0.1)',
      marginBottom: '2rem'
    }}>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(200px, 1fr))', gap: '1rem' }}>
        {/* 关键词搜索 */}
        <input
          type="text"
          placeholder="🔍 搜索美食名称..."
          value={keyword}
          onChange={(e) => setKeyword(e.target.value)}
          style={{
            padding: '0.75rem',
            border: '2px solid #e5e7eb',
            borderRadius: '8px',
            fontSize: '1rem'
          }}
        />

        {/* 分类筛选 */}
        <select
          value={category}
          onChange={(e) => setCategory(e.target.value)}
          style={{
            padding: '0.75rem',
            border: '2px solid #e5e7eb',
            borderRadius: '8px',
            fontSize: '1rem'
          }}
        >
          <option value="">全部分类</option>
          {categories.map(cat => (
            <option key={cat} value={cat}>{cat}</option>
          ))}
        </select>

        {/* 价格区间 */}
        <input
          type="number"
          placeholder="最低价格"
          value={minPrice}
          onChange={(e) => setMinPrice(e.target.value)}
          style={{
            padding: '0.75rem',
            border: '2px solid #e5e7eb',
            borderRadius: '8px',
            fontSize: '1rem'
          }}
        />

        <input
          type="number"
          placeholder="最高价格"
          value={maxPrice}
          onChange={(e) => setMaxPrice(e.target.value)}
          style={{
            padding: '0.75rem',
            border: '2px solid #e5e7eb',
            borderRadius: '8px',
            fontSize: '1rem'
          }}
        />

        {/* 评分筛选 */}
        <select
          value={minRating}
          onChange={(e) => setMinRating(e.target.value)}
          style={{
            padding: '0.75rem',
            border: '2px solid #e5e7eb',
            borderRadius: '8px',
            fontSize: '1rem'
          }}
        >
          <option value="">全部评分</option>
          <option value="4.5">4.5星以上</option>
          <option value="4.0">4.0星以上</option>
          <option value="3.5">3.5星以上</option>
        </select>

        {/* 排序 */}
        <select
          value={sortBy}
          onChange={(e) => setSortBy(e.target.value)}
          style={{
            padding: '0.75rem',
            border: '2px solid #e5e7eb',
            borderRadius: '8px',
            fontSize: '1rem'
          }}
        >
          <option value="rating">按评分排序</option>
          <option value="price_asc">价格从低到高</option>
          <option value="price_desc">价格从高到低</option>
        </select>
      </div>

      <div style={{ display: 'flex', gap: '1rem', marginTop: '1rem' }}>
        <button
          onClick={handleSearch}
          style={{
            flex: 1,
            padding: '0.75rem',
            background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
            color: 'white',
            border: 'none',
            borderRadius: '8px',
            fontSize: '1rem',
            fontWeight: 'bold',
            cursor: 'pointer'
          }}
        >
          🔍 搜索
        </button>
        <button
          onClick={handleReset}
          style={{
            padding: '0.75rem 2rem',
            background: '#6b7280',
            color: 'white',
            border: 'none',
            borderRadius: '8px',
            fontSize: '1rem',
            cursor: 'pointer'
          }}
        >
          重置
        </button>
      </div>
    </div>
  )
}
