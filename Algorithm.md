
```markdown
## 📋 项目概述

本项目是一个基于 **FastAPI** 的智能美食推荐系统，集成了 **Claude AI** 大模型，实现了个性化推荐、智能对话和用户行为分析等功能。

---

## 🗄️ 数据库设计

### 使用的数据库
- **MySQL 8.0**
- 连接方式：`pymysql` 驱动

### 数据库连接配置
```python
# database.py
import pymysql

DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password',
    'database': 'food_recommendation',
    'charset': 'utf8mb4'
}

def get_db():
    return pymysql.connect(**DB_CONFIG)
```

### 核心数据表

#### 1. users (用户表)
```sql
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### 2. foods (美食表)
```sql
CREATE TABLE foods (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    description TEXT,
    image_url VARCHAR(255),
    rating DECIMAL(3,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### 3. favorites (收藏表)
```sql
CREATE TABLE favorites (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    food_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (food_id) REFERENCES foods(id)
);
```

#### 4. ratings (评分表)
```sql
CREATE TABLE ratings (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    food_id INT NOT NULL,
    rating INT CHECK (rating BETWEEN 1 AND 5),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (food_id) REFERENCES foods(id)
);
```

---

## 🤖 大模型 API 集成

### Claude AI API 配置

#### API 密钥管理
```python
# main.py
ANTHROPIC_API_KEY = "your_anthropic_api_key"
```

#### API 调用实现
```python
import anthropic

client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)

def call_claude_api(user_message, system_prompt=""):
    """调用 Claude API"""
    response = client.messages.create(
        model="claude-sonnet-4-20250514",  # Claude 4.5 Sonnet
        max_tokens=8096,
        system=system_prompt,
        messages=[{
            "role": "user",
            "content": user_message
        }]
    )
    return response.content[0].text
```

### 应用场景

#### 1. 智能推荐生成
```python
@app.post("/api/recommend")
async def get_recommendations(request: RecommendRequest):
    # 构建系统提示词
    system_prompt = """你是一个专业的美食推荐助手。
    根据用户的偏好和历史行为，推荐最合适的美食。"""
    
    # 构建用户消息
    user_message = f"""
    用户偏好：{request.preferences}
    美食数据库：{foods_data}
    请推荐5道美食，JSON格式返回。
    """
    
    # 调用 Claude API
    ai_response = call_claude_api(user_message, system_prompt)
    recommendations = parse_json(ai_response)
    
    return recommendations
```

#### 2. 对话式推荐
```python
@app.post("/api/chat")
async def chat_recommend(request: ChatRequest):
    system_prompt = """你是美食推荐专家，通过对话了解用户需求。"""
    
    # 包含历史对话记录
    conversation_history = build_conversation(request.messages)
    
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=2048,
        system=system_prompt,
        messages=conversation_history
    )
    
    return {"reply": response.content[0].text}
```

---

## 🧮 推荐算法

### 1. 协同过滤算法

#### 基于用户的协同过滤
```python
def user_based_collaborative_filtering(user_id, top_n=5):
    """基于用户相似度的推荐"""
    # 1. 获取用户评分矩阵
    user_ratings = get_user_ratings_matrix()
    
    # 2. 计算用户相似度（余弦相似度）
    similarities = cosine_similarity(user_ratings)
    
    # 3. 找到最相似的用户
    similar_users = get_top_similar_users(user_id, similarities)
    
    # 4. 推荐相似用户喜欢但当前用户未尝试的美食
    recommendations = []
    for similar_user in similar_users:
        foods = get_user_favorites(similar_user)
        recommendations.extend(foods)
    
    return deduplicate_and_rank(recommendations, top_n)
```

#### 基于物品的协同过滤
```python
def item_based_collaborative_filtering(user_id, top_n=5):
    """基于美食相似度的推荐"""
    # 1. 获取用户已喜欢的美食
    user_favorites = get_user_favorites(user_id)
    
    # 2. 计算美食相似度矩阵
    item_similarities = calculate_item_similarity()
    
    # 3. 推荐与用户喜欢的美食相似的其他美食
    recommendations = []
    for food in user_favorites:
        similar_foods = get_similar_foods(food, item_similarities)
        recommendations.extend(similar_foods)
    
    return deduplicate_and_rank(recommendations, top_n)
```

### 2. 基于内容的推荐

```python
def content_based_recommendation(user_id, top_n=5):
    """基于美食特征的推荐"""
    # 1. 分析用户历史偏好
    user_profile = build_user_profile(user_id)
    
    # 2. 提取美食特征（类别、口味、价格等）
    food_features = extract_food_features()
    
    # 3. 计算美食与用户画像的匹配度
    scores = []
    for food in food_features:
        score = calculate_match_score(user_profile, food)
        scores.append((food['id'], score))
    
    # 4. 返回得分最高的美食
    return sorted(scores, key=lambda x: x[1], reverse=True)[:top_n]
```

### 3. AI 增强的混合推荐

```python
def ai_hybrid_recommendation(user_id, preferences, top_n=5):
    """结合传统算法和 AI 的混合推荐"""
    
    # 1. 协同过滤推荐
    cf_recommendations = user_based_collaborative_filtering(user_id, top_n=10)
    
    # 2. 基于内容推荐
    cb_recommendations = content_based_recommendation(user_id, top_n=10)
    
    # 3. 合并候选集
    candidates = merge_recommendations(cf_recommendations, cb_recommendations)
    
    # 4. 使用 Claude AI 进行二次排序和解释
    system_prompt = """你是美食推荐专家，基于用户画像对候选美食进行排序。"""
    
    user_message = f"""
    用户偏好：{preferences}
    候选美食：{candidates}
    
    请从以下角度重新排序并给出推荐理由：
    1. 与用户偏好的匹配度
    2. 美食的综合评分
    3. 季节性和新鲜度
    
    返回 JSON 格式：
    [
        {{"food_id": 1, "name": "xxx", "score": 0.95, "reason": "..."}}
    ]
    """
    
    ai_response = call_claude_api(user_message, system_prompt)
    final_recommendations = parse_and_validate(ai_response)
    
    return final_recommendations[:top_n]
```

---

## 🔐 用户认证

### JWT Token 机制

```python
from datetime import datetime, timedelta
import jwt

SECRET_KEY = "your-secret-key-keep-it-safe"
ALGORITHM = "HS256"

def create_access_token(data: dict):
    """生成 JWT Token"""
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(hours=24)
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token: str):
    """验证 Token"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token已过期")
    except jwt.JWTError:
        raise HTTPException(status_code=401, detail="无效的Token")
```

---

## 📊 推荐系统流程

```
1. 用户登录 → 生成 JWT Token
         ↓
2. 用户行为收集（收藏、评分、浏览）
         ↓
3. 构建用户画像
         ↓
4. 推荐算法计算
   ├─ 协同过滤
   ├─ 基于内容
   └─ AI 增强排序
         ↓
5. Claude AI 生成推荐理由
         ↓
6. 返回个性化推荐结果
```

---

## 🚀 性能优化

### 1. 数据库查询优化
```python
# 使用索引
CREATE INDEX idx_user_id ON favorites(user_id);
CREATE INDEX idx_food_id ON favorites(food_id);
CREATE INDEX idx_category ON foods(category);

# 查询优化
def get_user_favorites_optimized(user_id):
    query = """
        SELECT f.* FROM foods f
        INNER JOIN favorites fav ON f.id = fav.food_id
        WHERE fav.user_id = %s
        ORDER BY fav.created_at DESC
    """
    # 使用 JOIN 代替多次查询
```

### 2. API 响应缓存
```python
from functools import lru_cache

@lru_cache(maxsize=100)
def get_popular_foods():
    """缓存热门美食列表"""
    # 1小时内重复请求直接返回缓存
    pass
```

---

## 📈 未来优化方向

1. **引入向量数据库**：使用 Pinecone/Milvus 存储美食和用户的向量表示
2. **实时推荐**：基于 Redis 实现实时协同过滤
3. **A/B 测试**：对比不同推荐算法的效果
4. **多模态推荐**：结合美食图片使用视觉 AI 增强推荐
5. **冷启动优化**：新用户使用基于流行度和 AI 对话的推荐策略

---

## 🛠️ 技术栈总结

| 类别 | 技术 |
|------|------|
| **后端框架** | FastAPI |
| **数据库** | MySQL 8.0 + pymysql |
| **AI 模型** | Claude 4.5 Sonnet (Anthropic API) |
| **认证** | JWT (pyjwt) |
| **推荐算法** | 协同过滤 + 基于内容 + AI 增强 |
| **前端** | React + React Router + Vite |

---
*Thinking...*

> 用户要我解答两个问题：
> 1. 数据库/文件存储：几个表，表设计
> 2. 类设计：有几个类，每个类有什么变量、什么功能
> 
> 根据之前的上下文，这是一个FastAPI的美食推荐系统项目。我需要总结：
> 
> ## (1) 数据库设计
> 
> 从之前的信息看，使用MySQL数据库，有4个主要的表：
> - users表：用户信息
> - foods表：美食信息
> - favorites表：收藏关系
> - ratings表：评分信息
> 
> ## (2) 类设计
> 
> 这是一个FastAPI项目，从代码结构来看，应该涉及：
> - Pydantic模型类（用于数据验证）
> - 可能的业务逻辑类
> 
> 让我详细回答这两个问题。

## (1) 数据库设计 - 4个核心表

### **users 表（用户表）**
```sql
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```
- **用途**：存储用户账号信息
- **字段**：用户ID、用户名（唯一）、加密密码、注册时间

### **foods 表（美食表）**
```sql
CREATE TABLE foods (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    description TEXT,
    image_url VARCHAR(255),
    rating DECIMAL(3,2),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```
- **用途**：存储美食基础信息
- **字段**：美食ID、名称、分类、描述、图片URL、评分、创建时间

### **favorites 表（收藏表）**
```sql
CREATE TABLE favorites (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    food_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (food_id) REFERENCES foods(id)
);
```
- **用途**：记录用户收藏的美食
- **字段**：收藏ID、用户ID（外键）、美食ID（外键）、收藏时间
- **关系**：多对多关系表

### **ratings 表（评分表）**
```sql
CREATE TABLE ratings (
    id INT PRIMARY KEY AUTO_INCREMENT,
    user_id INT NOT NULL,
    food_id INT NOT NULL,
    rating INT CHECK (rating BETWEEN 1 AND 5),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (food_id) REFERENCES foods(id)
);
```
- **用途**：记录用户对美食的评分
- **字段**：评分ID、用户ID（外键）、美食ID（外键）、评分值（1-5）、评分时间

---

## (2) 类设计 - Pydantic 数据模型类

### **用户相关类**

#### **UserRegister** - 注册请求
```python
class UserRegister(BaseModel):
    username: str
    password: str
```
- **变量**：username（用户名）、password（密码）
- **功能**：验证注册数据格式

#### **UserLogin** - 登录请求
```python
class UserLogin(BaseModel):
    username: str
    password: str
```
- **变量**：username、password
- **功能**：验证登录数据格式

### **美食相关类**

#### **FoodCreate** - 创建美食
```python
class FoodCreate(BaseModel):
    name: str
    category: str
    description: str
    image_url: Optional[str] = None
```
- **变量**：name（名称）、category（分类）、description（描述）、image_url（图片）
- **功能**：验证新增美食数据

#### **FoodResponse** - 美食响应
```python
class FoodResponse(BaseModel):
    id: int
    name: str
    category: str
    description: str
    image_url: Optional[str]
    rating: Optional[float]
```
- **变量**：完整美食信息
- **功能**：API返回美食数据

### **推荐相关类**

#### **RecommendRequest** - 推荐请求
```python
class RecommendRequest(BaseModel):
    user_id: Optional[int] = None
    preferences: Optional[str] = None
    limit: int = 5
```
- **变量**：user_id（用户ID）、preferences（偏好描述）、limit（推荐数量）
- **功能**：接收推荐参数

#### **ChatRequest** - 对话请求
```python
class ChatRequest(BaseModel):
    message: str
    user_id: Optional[int] = None
    history: Optional[List[dict]] = []
```
- **变量**：message（用户消息）、user_id、history（历史对话）
- **功能**：AI对话推荐

### **收藏相关类**

#### **FavoriteRequest** - 收藏请求
```python
class FavoriteRequest(BaseModel):
    user_id: int
    food_id: int
```
- **变量**：user_id、food_id
- **功能**：添加收藏

#### **RatingRequest** - 评分请求
```python
class RatingRequest(BaseModel):
    user_id: int
    food_id: int
    rating: int  # 1-5
```
- **变量**：user_id、food_id、rating（评分值）
- **功能**：提交评分，验证评分范围

### **推荐算法类（假设）**

#### **RecommendationEngine** - 推荐引擎
```python
class RecommendationEngine:
    # 变量
    db_connection: pymysql.Connection
    ai_client: anthropic.Anthropic
    
    # 方法/功能
    def collaborative_filtering(user_id): ...  # 协同过滤
    def content_based(user_id): ...            # 基于内容
    def ai_enhanced_recommend(candidates): ... # AI增强
    def get_user_profile(user_id): ...         # 用户画像
```

---

## 总结

**数据库层面**：4张表，分别管理用户、美食、收藏、评分  
**类设计层面**：8-10个Pydantic模型类，负责数据验证和序列化，另有推荐算法引擎类处理业务逻辑