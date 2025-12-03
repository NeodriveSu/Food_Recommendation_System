import { useState, useEffect } from 'react';
import { Card, Select, Input, message } from 'antd';
import { HeartOutlined, HeartFilled } from '@ant-design/icons';
import axios from 'axios';

const { Option } = Select;

export default function FoodList() {
  const [foods, setFoods] = useState([]);
  const [categories, setCategories] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState(null);
  const [searchText, setSearchText] = useState('');
  const [favorites, setFavorites] = useState(new Set());

  useEffect(() => {
    fetchCategories();
    fetchFoods();
    fetchFavorites();
  }, []);

  const fetchCategories = async () => {
    try {
      const response = await axios.get('http://localhost:8000/api/categories');
      setCategories(response.data);
    } catch (error) {
      console.error('获取分类失败:', error);
    }
  };

  const fetchFoods = async (category = null, search = null) => {
    try {
      let url = 'http://localhost:8000/api/foods';
      const params = {};
      if (category) params.category = category;
      if (search) params.search = search;
      
      const response = await axios.get(url, { params });
      setFoods(response.data);
    } catch (error) {
      console.error('获取美食失败:', error);
    }
  };

  const fetchFavorites = async () => {
    const token = localStorage.getItem('token');
    if (!token) {
      console.log('未登录，跳过获取收藏');
      return;
    }

    try {
      const response = await axios.get('http://localhost:8000/api/favorites', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      const favoriteIds = new Set(response.data.map(food => food.id));
      setFavorites(favoriteIds);
    } catch (error) {
      console.error('获取收藏列表失败:', error);
      if (error.response?.status === 401) {
        console.log('Token失效，清除登录状态');
        setFavorites(new Set());
      }
    }
  };

  const handleFavorite = async (foodId) => {
    const token = localStorage.getItem('token');
    
    if (!token) {
      message.warning('请先登录后再收藏');
      return;
    }

    const isFavorited = favorites.has(foodId);

    try {
      if (isFavorited) {
        await axios.delete(`http://localhost:8000/api/favorites/${foodId}`, {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        });
        message.success('已取消收藏');
        setFavorites(prev => {
          const newSet = new Set(prev);
          newSet.delete(foodId);
          return newSet;
        });
      } else {
        await axios.post(`http://localhost:8000/api/favorites/${foodId}`, {}, {
          headers: {
            'Authorization': `Bearer ${token}`
          }
        });
        message.success('收藏成功');
        setFavorites(prev => new Set([...prev, foodId]));
      }
    } catch (error) {
      console.error('收藏操作失败:', error);
      if (error.response?.status === 401) {
        message.error('登录已过期，请重新登录');
        localStorage.removeItem('token');
        localStorage.removeItem('username');
        setTimeout(() => window.location.href = '/login', 1500);
      } else {
        message.error('操作失败，请重试');
      }
    }
  };

  const handleCategoryChange = (value) => {
    setSelectedCategory(value);
    fetchFoods(value, searchText);
  };

  const handleSearch = (value) => {
    setSearchText(value);
    fetchFoods(selectedCategory, value);
  };

  return (
    <div style={{ padding: '24px' }}>
      <div style={{ marginBottom: '24px', display: 'flex', gap: '16px' }}>
        <Input.Search
          placeholder="搜索美食"
          onSearch={handleSearch}
          style={{ width: 300 }}
          allowClear
        />
        <Select
          placeholder="选择分类"
          style={{ width: 200 }}
          onChange={handleCategoryChange}
          allowClear
        >
          {categories.map(cat => (
            <Option key={cat.id} value={cat.name}>{cat.name}</Option>
          ))}
        </Select>
      </div>

      <div style={{ 
        display: 'grid', 
        gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', 
        gap: '24px' 
      }}>
        {foods.map(food => (
          <Card
            key={food.id}
            cover={
              <img 
                alt={food.name} 
                src={food.image} 
                style={{ height: '200px', objectFit: 'cover' }} 
              />
            }
            actions={[
              favorites.has(food.id) ? (
                <HeartFilled 
                  key="heart" 
                  style={{ color: 'red' }} 
                  onClick={() => handleFavorite(food.id)} 
                />
              ) : (
                <HeartOutlined 
                  key="heart" 
                  onClick={() => handleFavorite(food.id)} 
                />
              )
            ]}
          >
            <Card.Meta
              title={food.name}
              description={
                <>
                  <div>{food.description}</div>
                  <div style={{ marginTop: '8px' }}>
                    <span style={{ 
                      color: '#ff4d4f', 
                      fontSize: '18px', 
                      fontWeight: 'bold' 
                    }}>
                      ¥{food.price}
                    </span>
                    <span style={{ float: 'right' }}>⭐ {food.rating}</span>
                  </div>
                  <div style={{ marginTop: '4px', color: '#999' }}>
                    {food.category}
                  </div>
                </>
              }
            />
          </Card>
        ))}
      </div>
    </div>
  );
}
