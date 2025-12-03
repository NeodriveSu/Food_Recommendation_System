from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pydantic import BaseModel
from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import Optional
import jwt

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SQLALCHEMY_DATABASE_URL = "sqlite:///./food_system.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

SECRET_KEY = "your-secret-key"
ALGORITHM = "HS256"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)

class Food(Base):
    __tablename__ = "foods"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(String)
    price = Column(Float)
    rating = Column(Float)
    category = Column(String)
    image = Column(String)

class Favorite(Base):
    __tablename__ = "favorites"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    food_id = Column(Integer, ForeignKey("foods.id"))
    created_at = Column(DateTime, default=datetime.utcnow)

class UserLogin(BaseModel):
    username: str
    password: str

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 🔥 最简单的token验证 - 直接从请求头获取
from fastapi import Request

def get_current_user(request: Request, db: Session = Depends(get_db)):
    auth_header = request.headers.get("authorization")
    print(f"🔍 Authorization header: {auth_header}")
    
    if not auth_header:
        print("❌ 没有Authorization header")
        raise HTTPException(status_code=401, detail="未登录")
    
    if not auth_header.startswith("Bearer "):
        print("❌ Token格式错误")
        raise HTTPException(status_code=401, detail="Token格式错误")
    
    token = auth_header.replace("Bearer ", "")
    print(f"🔑 提取的token: {token[:30]}...")
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        print(f"✅ Token解析成功，用户: {username}")
        
        user = db.query(User).filter(User.username == username).first()
        if not user:
            print(f"❌ 用户不存在: {username}")
            raise HTTPException(status_code=401, detail="用户不存在")
        
        print(f"✅ 用户验证成功: {username} (ID: {user.id})")
        return user
    except jwt.ExpiredSignatureError:
        print("❌ Token已过期")
        raise HTTPException(status_code=401, detail="Token已过期")
    except Exception as e:
        print(f"❌ Token验证失败: {e}")
        raise HTTPException(status_code=401, detail="Token无效")

@app.post("/api/login")
async def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username).first()
    if not db_user or not pwd_context.verify(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="用户名或密码错误")
    
    token = jwt.encode(
        {"sub": user.username, "exp": datetime.utcnow() + timedelta(days=7)}, 
        SECRET_KEY, 
        algorithm=ALGORITHM
    )
    print(f"🎫 用户 {user.username} 登录成功，token: {token[:30]}...")
    return {"token": token, "username": user.username}

@app.post("/api/register")
async def register(user: UserLogin, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.username == user.username).first()
    if existing:
        raise HTTPException(status_code=400, detail="用户名已存在")
    new_user = User(username=user.username, password=pwd_context.hash(user.password))
    db.add(new_user)
    db.commit()
    return {"message": "注册成功"}

@app.get("/api/categories")
async def get_categories():
    return [
        {"id": 1, "name": "烤肉"}, {"id": 2, "name": "面食"},
        {"id": 3, "name": "火锅"}, {"id": 4, "name": "点心"},
        {"id": 5, "name": "小吃"}, {"id": 6, "name": "川菜"},
        {"id": 7, "name": "粤菜"}, {"id": 8, "name": "湘菜"}
    ]

@app.get("/api/foods")
async def get_foods(category: Optional[str] = None, search: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(Food)
    if category:
        query = query.filter(Food.category == category)
    if search:
        query = query.filter(Food.name.contains(search))
    return query.all()


# 智能推荐接口（替换原有的 /api/foods/recommend）
from sqlalchemy import func, desc

@app.get("/api/foods/recommend")
async def get_recommend(request: Request, db: Session = Depends(get_db)):
    """
    智能推荐逻辑：
    1. 如果用户已登录，基于收藏推荐相似美食
    2. 否则推荐热门美食
    """
    auth_header = request.headers.get("authorization")
    current_user = None
    
    if auth_header and auth_header.startswith("Bearer "):
        try:
            token = auth_header.replace("Bearer ", "")
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            username = payload.get("sub")
            current_user = db.query(User).filter(User.username == username).first()
        except:
            pass
    
    recommended = []
    
    if current_user:
        favorite_categories = db.query(Food.category).join(Favorite).filter(
            Favorite.user_id == current_user.id
        ).distinct().all()
        
        if favorite_categories:
            categories = [c[0] for c in favorite_categories]
            already_favorited = db.query(Favorite.food_id).filter(
                Favorite.user_id == current_user.id
            ).all()
            favorited_ids = [f[0] for f in already_favorited]
            
            recommended = db.query(Food).filter(
                Food.category.in_(categories),
                ~Food.id.in_(favorited_ids) if favorited_ids else True,
                Food.rating >= 4.0
            ).order_by(desc(Food.rating)).limit(6).all()
    
    if not recommended:
        popular = db.query(
            Food,
            func.count(Favorite.id).label('fav_count')
        ).outerjoin(Favorite).group_by(Food.id).order_by(
            desc('fav_count'),
            desc(Food.rating)
        ).limit(6).all()
        recommended = [item[0] for item in popular]
    
    return recommended

@app.post("/api/favorites/{food_id}")
async def add_favorite(food_id: int, request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    
    existing = db.query(Favorite).filter(
        Favorite.user_id == user.id, 
        Favorite.food_id == food_id
    ).first()
    
    if existing:
        return {"message": "已收藏"}
    
    favorite = Favorite(user_id=user.id, food_id=food_id)
    db.add(favorite)
    db.commit()
    print(f"✅ 用户 {user.username} 收藏了美食 {food_id}")
    return {"message": "收藏成功"}

@app.delete("/api/favorites/{food_id}")
async def remove_favorite(food_id: int, request: Request, db: Session = Depends(get_db)):
    user = get_current_user(request, db)
    
    favorite = db.query(Favorite).filter(
        Favorite.user_id == user.id, 
        Favorite.food_id == food_id
    ).first()
    
    if favorite:
        db.delete(favorite)
        db.commit()
        print(f"✅ 用户 {user.username} 取消收藏美食 {food_id}")
    return {"message": "取消收藏"}

@app.get("/api/favorites")
async def get_favorites(request: Request, db: Session = Depends(get_db)):
    print("=" * 60)
    print("📥 收到获取收藏请求")
    user = get_current_user(request, db)
    
    favorites = db.query(Food).join(Favorite).filter(
        Favorite.user_id == user.id
    ).all()
    print(f"✅ 用户 {user.username} 的收藏列表: {len(favorites)} 个")
    print("=" * 60)
    return favorites

if __name__ == "__main__":
    import uvicorn
    Base.metadata.create_all(bind=engine)
    uvicorn.run(app, host="0.0.0.0", port=8000)

