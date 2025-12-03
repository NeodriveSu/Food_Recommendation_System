import { useState, useEffect } from 'react';
import { Card, Empty, Spin, message } from 'antd';
import { HeartFilled } from '@ant-design/icons';
import axios from 'axios';

export default function Favorites() {
  const [favorites, setFavorites] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchFavorites();
  }, []);

  const fetchFavorites = async () => {
    const token = localStorage.getItem('token');
    
    if (!token) {
      message.warning('请先登录');
      setLoading(false);
      return;
    }

    try {
      console.log('获取收藏列表，token:', token.substring(0, 20) + '...');
      const response = await axios.get('http://localhost:8000/api/favorites', {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      console.log('收藏列表响应:', response.data);
      setFavorites(response.data);
    } catch (error) {
      console.error('获取收藏失败:', error);
      if (error.response?.status === 401) {
        message.error('登录已过期，请重新登录');
        localStorage.removeItem('token');
        localStorage.removeItem('username');
        setTimeout(() => window.location.href = '/login', 1500);
      } else {
        message.error('获取收藏列表失败');
      }
      setFavorites([]);
    } finally {
      setLoading(false);
    }
  };

  const removeFavorite = async (foodId) => {
    const token = localStorage.getItem('token');
    
    try {
      await axios.delete(`http://localhost:8000/api/favorites/${foodId}`, {
        headers: {
          'Authorization': `Bearer ${token}`
        }
      });
      message.success('已取消收藏');
      fetchFavorites();
    } catch (error) {
      console.error('取消收藏失败:', error);
      message.error('操作失败，请重试');
    }
  };

  if (loading) {
    return (
      <div style={{ textAlign: 'center', padding: '100px' }}>
        <Spin size="large" />
      </div>
    );
  }

  return (
    <div style={{ padding: '24px' }}>
      <h1 style={{ fontSize: '28px', marginBottom: '24px' }}>
        <HeartFilled style={{ color: 'red', marginRight: '8px' }} />
        我的收藏
      </h1>

      {favorites.length === 0 ? (
        <Empty description="暂无收藏，快去收藏你喜欢的美食吧！" />
      ) : (
        <div style={{ 
          display: 'grid', 
          gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))', 
          gap: '24px' 
        }}>
          {favorites.map(food => (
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
                <HeartFilled 
                  key="heart" 
                  style={{ color: 'red' }} 
                  onClick={() => removeFavorite(food.id)} 
                />
              ]}
            >
              <Card.Meta
                title={food.name}
                description={
                  <>
                    <div>{food.description}</div>
                    <div style={{ marginTop: '8px' }}>
                      <span style={{ color: '#ff4d4f', fontSize: '18px', fontWeight: 'bold' }}>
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
      )}
    </div>
  );
}
