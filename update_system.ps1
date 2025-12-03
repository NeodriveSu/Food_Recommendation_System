# 美食推荐系统自动更新脚本
Write-Host "🚀 开始更新美食推荐系统..." -ForegroundColor Green

# ============ 后端更新 ============

# 1. 更新 models.py - 添加收藏和评论表
Write-Host "📦 更新数据库模型..." -ForegroundColor Yellow
@"
from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Food(Base):
    __tablename__ = "foods"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(String(200))
    category = Column(String(50))
    price = Column(Float)
    rating = Column(Float)
    image = Column(String(500))
    created_at = Column(DateTime, default=datetime.now)

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(200), nullable=False)
    created_at = Column(DateTime, default=datetime.now)

class Favorite(Base):
    __tablename__ = "favorites"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    food_id = Column(Integer, ForeignKey('foods.id'))
    created_at = Column(DateTime, default=datetime.now)

class Review(Base):
    __tablename__ = "reviews"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    food_id = Column(Integer, ForeignKey('foods.id'))
    rating = Column(Float)
    comment = Column(Text)
    created_at = Column(DateTime, default=datetime.now)
"@ | Out-File -FilePath "backend\models.py" -Encoding UTF8

# 2. 更新 main.py - 添加新API
Write-Host "🔧 更新后端API..." -ForegroundColor Yellow
@"
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import func
from pydantic import BaseModel, EmailStr
from typing import List, Optional
import models
from database import engine, get_db
from auth import get_password_hash, verify_password, create_access_token, get_current_user

# 创建数据库表
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ========== Pydantic 模型 ==========
class UserRegister(BaseModel):
    username: str
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class FoodResponse(BaseModel):
    id: int
    name: str
    description: str
    category: str
    price: float
    rating: float
    image: str
    is_favorited: Optional[bool] = False
    
    class Config:
        from_attributes = True

class ReviewCreate(BaseModel):
    food_id: int
    rating: float
    comment: str

class ReviewResponse(BaseModel):
    id: int
    user_id: int
    username: str
    rating: float
    comment: str
    created_at: str
    
    class Config:
        from_attributes = True

# ========== 初始化数据 ==========
@app.on_event("startup")
async def startup_event():
    db = next(get_db())
    if db.query(models.Food).count() == 0:
        foods_data = [
            {"name": "宫保鸡丁", "description": "经典川菜", "category": "川菜", "price": 38, "rating": 4.5, "image": "https://via.placeholder.com/200"},
            {"name": "麻婆豆腐", "description": "麻辣鲜香", "category": "川菜", "price": 28, "rating": 4.3, "image": "https://via.placeholder.com/200"},
            {"name": "水煮鱼", "description": "麻辣鲜嫩", "category": "川菜", "price": 68, "rating": 4.7, "image": "https://via.placeholder.com/200"},
            {"name": "东坡肉", "description": "肥而不腻", "category": "浙菜", "price": 58, "rating": 4.6, "image": "https://via.placeholder.com/200"},
            {"name": "佛跳墙", "description": "山珍海味", "category": "闽菜", "price": 298, "rating": 4.9, "image": "https://via.placeholder.com/200"},
            {"name": "清蒸鲈鱼", "description": "鲜嫩爽滑", "category": "粤菜", "price": 78, "rating": 4.5, "image": "https://via.placeholder.com/200"},
            {"name": "红烧狮子头", "description": "肉香四溢", "category": "淮扬菜", "price": 42, "rating": 4.4, "image": "https://via.placeholder.com/200"},
            {"name": "担担面", "description": "麻辣鲜香", "category": "川菜", "price": 18, "rating": 4.3, "image": "https://via.placeholder.com/200"},
            {"name": "葱烧海参", "description": "软糯弹牙", "category": "鲁菜", "price": 158, "rating": 4.7, "image": "https://via.placeholder.com/200"},
            {"name": "叫花鸡", "description": "香气扑鼻", "category": "苏菜", "price": 88, "rating": 4.6, "image": "https://via.placeholder.com/200"},
            {"name": "麻辣香锅", "description": "香辣过瘾", "category": "川菜", "price": 65, "rating": 4.5, "image": "https://via.placeholder.com/200"},
            {"name": "水晶虾饺", "description": "晶莹剔透", "category": "点心", "price": 32, "rating": 4.7, "image": "https://via.placeholder.com/200"},
        ]
        for food in foods_data:
            db.add(models.Food(**food))
        db.commit()

# ========== 用户相关 ==========
@app.post("/api/register", response_model=Token)
async def register(user: UserRegister, db: Session = Depends(get_db)):
    if db.query(models.User).filter(models.User.username == user.username).first():
        raise HTTPException(status_code=400, detail="用户名已存在")
    if db.query(models.User).filter(models.User.email == user.email).first():
        raise HTTPException(status_code=400, detail="邮箱已被注册")
    
    hashed_password = get_password_hash(user.password)
    db_user = models.User(username=user.username, email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/login", response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="用户名或密码错误")
    
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/api/me")
async def get_me(current_user: models.User = Depends(get_current_user)):
    return {"id": current_user.id, "username": current_user.username, "email": current_user.email}

# ========== 美食相关 ==========
@app.get("/api/foods")
async def get_foods(current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    foods = db.query(models.Food).all()
    food_list = []
    for food in foods:
        is_favorited = db.query(models.Favorite).filter(
            models.Favorite.user_id == current_user.id,
            models.Favorite.food_id == food.id
        ).first() is not None
        
        food_dict = {
            "id": food.id,
            "name": food.name,
            "description": food.description,
            "category": food.category,
            "price": food.price,
            "rating": food.rating,
            "image": food.image,
            "is_favorited": is_favorited
        }
        food_list.append(food_dict)
    
    return {"foods": food_list}

@app.get("/api/foods/{food_id}")
async def get_food_detail(food_id: int, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    food = db.query(models.Food).filter(models.Food.id == food_id).first()
    if not food:
        raise HTTPException(status_code=404, detail="美食不存在")
    
    is_favorited = db.query(models.Favorite).filter(
        models.Favorite.user_id == current_user.id,
        models.Favorite.food_id == food_id
    ).first() is not None
    
    return {
        "id": food.id,
        "name": food.name,
        "description": food.description,
        "category": food.category,
        "price": food.price,
        "rating": food.rating,
        "image": food.image,
        "is_favorited": is_favorited
    }

# ========== 收藏功能 ==========
@app.post("/api/favorites/{food_id}")
async def add_favorite(food_id: int, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    existing = db.query(models.Favorite).filter(
        models.Favorite.user_id == current_user.id,
        models.Favorite.food_id == food_id
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="已经收藏过了")
    
    favorite = models.Favorite(user_id=current_user.id, food_id=food_id)
    db.add(favorite)
    db.commit()
    return {"message": "收藏成功"}

@app.delete("/api/favorites/{food_id}")
async def remove_favorite(food_id: int, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    favorite = db.query(models.Favorite).filter(
        models.Favorite.user_id == current_user.id,
        models.Favorite.food_id == food_id
    ).first()
    
    if not favorite:
        raise HTTPException(status_code=404, detail="未收藏该美食")
    
    db.delete(favorite)
    db.commit()
    return {"message": "取消收藏成功"}

@app.get("/api/favorites")
async def get_favorites(current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    favorites = db.query(models.Favorite).filter(models.Favorite.user_id == current_user.id).all()
    food_ids = [f.food_id for f in favorites]
    foods = db.query(models.Food).filter(models.Food.id.in_(food_ids)).all()
    
    food_list = []
    for food in foods:
        food_list.append({
            "id": food.id,
            "name": food.name,
            "description": food.description,
            "category": food.category,
            "price": food.price,
            "rating": food.rating,
            "image": food.image,
            "is_favorited": True
        })
    
    return {"foods": food_list}

# ========== 评论功能 ==========
@app.post("/api/reviews")
async def create_review(review: ReviewCreate, current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    db_review = models.Review(
        user_id=current_user.id,
        food_id=review.food_id,
        rating=review.rating,
        comment=review.comment
    )
    db.add(db_review)
    db.commit()
    
    # 更新美食平均评分
    avg_rating = db.query(func.avg(models.Review.rating)).filter(models.Review.food_id == review.food_id).scalar()
    food = db.query(models.Food).filter(models.Food.id == review.food_id).first()
    if food:
        food.rating = round(avg_rating, 1)
        db.commit()
    
    return {"message": "评论成功"}

@app.get("/api/reviews/{food_id}")
async def get_reviews(food_id: int, db: Session = Depends(get_db)):
    reviews = db.query(models.Review, models.User.username).join(
        models.User, models.Review.user_id == models.User.id
    ).filter(models.Review.food_id == food_id).all()
    
    review_list = []
    for review, username in reviews:
        review_list.append({
            "id": review.id,
            "user_id": review.user_id,
            "username": username,
            "rating": review.rating,
            "comment": review.comment,
            "created_at": review.created_at.strftime("%Y-%m-%d %H:%M:%S")
        })
    
    return {"reviews": review_list}
"@ | Out-File -FilePath "backend\main.py" -Encoding UTF8

# ============ 前端更新 ============

# 3. 更新 API
Write-Host "🌐 更新前端API..." -ForegroundColor Yellow
@"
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
    config.headers.Authorization = ``Bearer `${token}``
  }
  return config
})

export const foodAPI = {
  getList: () => apiClient.get('/foods').then(res => res.data),
  getDetail: (id) => apiClient.get(``/foods/`${id}``).then(res => res.data)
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
  add: (foodId) => apiClient.post(``/favorites/`${foodId}``).then(res => res.data),
  remove: (foodId) => apiClient.delete(``/favorites/`${foodId}``).then(res => res.data),
  getList: () => apiClient.get('/favorites').then(res => res.data)
}

export const reviewAPI = {
  create: (data) => apiClient.post('/reviews', data).then(res => res.data),
  getList: (foodId) => apiClient.get(``/reviews/`${foodId}``).then(res => res.data)
}

export const authAPI = userAPI
"@ | Out-File -FilePath "frontend\src\api\index.js" -Encoding UTF8

Write-Host "✅ 更新完成！" -ForegroundColor Green
Write-Host "📌 接下来需要手动创建前端组件，请继续..." -ForegroundColor Cyan