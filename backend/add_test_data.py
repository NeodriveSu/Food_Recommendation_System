from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.models import Food

db = SessionLocal()

# 添加测试美食数据
foods = [
    {"name": "水煮鱼", "description": "麻辣鲜嫩", "category": "川菜", "price": 68.0, "rating": 4.7},
    {"name": "东坡肉", "description": "肥而不腻", "category": "浙菜", "price": 58.0, "rating": 4.6},
    {"name": "佛跳墙", "description": "山珍海味", "category": "闽菜", "price": 298.0, "rating": 4.9},
    {"name": "清蒸鲈鱼", "description": "鲜嫩爽滑", "category": "粤菜", "price": 78.0, "rating": 4.5},
    {"name": "红烧狮子头", "description": "肉香四溢", "category": "淮扬菜", "price": 42.0, "rating": 4.4},
    {"name": "担担面", "description": "麻辣鲜香", "category": "川菜", "price": 18.0, "rating": 4.3},
    {"name": "葱烧海参", "description": "软糯弹牙", "category": "鲁菜", "price": 158.0, "rating": 4.7},
    {"name": "叫花鸡", "description": "香气扑鼻", "category": "苏菜", "price": 88.0, "rating": 4.6},
    {"name": "麻辣香锅", "description": "香辣过瘾", "category": "川菜", "price": 65.0, "rating": 4.5},
    {"name": "水晶虾饺", "description": "晶莹剔透", "category": "点心", "price": 32.0, "rating": 4.7},
    {"name": "回锅肉", "description": "咸香下饭", "category": "川菜", "price": 38.0, "rating": 4.4},
    {"name": "松鼠桂鱼", "description": "外脆里嫩", "category": "苏菜", "price": 128.0, "rating": 4.8},
    {"name": "煎饼果子", "description": "香脆可口", "category": "小吃", "price": 12.0, "rating": 4.2},
    {"name": "兰州拉面", "description": "汤清面劲", "category": "面食", "price": 25.0, "rating": 4.5},
    {"name": "毛血旺", "description": "麻辣鲜香", "category": "川菜", "price": 68.0, "rating": 4.6},
    {"name": "西湖醋鱼", "description": "酸甜适口", "category": "浙菜", "price": 78.0, "rating": 4.5},
    {"name": "烤全羊", "description": "皮脆肉嫩", "category": "新疆菜", "price": 198.0, "rating": 4.9},
    {"name": "过桥米线", "description": "汤鲜味美", "category": "云南菜", "price": 35.0, "rating": 4.4},
    {"name": "锅包肉", "description": "酸甜酥脆", "category": "东北菜", "price": 45.0, "rating": 4.5},
    {"name": "肠粉", "description": "滑嫩爽口", "category": "点心", "price": 22.0, "rating": 4.6},
    {"name": "重庆小面", "description": "麻辣劲道", "category": "川菜", "price": 20.0, "rating": 4.4},
    {"name": "剁椒鱼头", "description": "鲜辣开胃", "category": "湘菜", "price": 75.0, "rating": 4.7},
    {"name": "羊肉泡馍", "description": "汤浓馍香", "category": "陕西菜", "price": 38.0, "rating": 4.3},
    {"name": "文昌鸡", "description": "皮爽肉滑", "category": "海南菜", "price": 98.0, "rating": 4.6},
    {"name": "生煎包", "description": "底脆汁多", "category": "点心", "price": 28.0, "rating": 4.7},
    {"name": "脆筒", "description": "天然奶油", "category": "点心", "price": 7.0, "rating": 4.6}
]

for food_data in foods:
    food = Food(**food_data)
    db.add(food)

db.commit()
print("✅ 测试数据添加成功！")
db.close()
