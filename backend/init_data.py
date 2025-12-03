from main import SessionLocal, Food, Base, engine
import os

# 删除旧数据库
if os.path.exists("food_system.db"):
    os.remove("food_system.db")
    print("✅ 已删除旧数据库")

# 重新创建数据库
Base.metadata.create_all(bind=engine)
print("✅ 已创建新数据库")

# 添加40条美食数据
db = SessionLocal()

foods = [
    # 烤肉类 (5条)
    Food(name="北京烤鸭", description="皮脆肉嫩，色泽红润，京城名菜", price=198.0, rating=4.8, category="烤肉", image="https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?w=500"),
    Food(name="新疆烤羊肉串", description="肉质鲜嫩，香气扑鼻", price=45.0, rating=4.6, category="烤肉", image="https://images.unsplash.com/photo-1529692236671-f1f6cf9683ba?w=500"),
    Food(name="韩式烤五花肉", description="肥瘦相间，口感丰富", price=88.0, rating=4.5, category="烤肉", image="https://images.unsplash.com/photo-1568051243851-f9b136146e97?w=500"),
    Food(name="炭火烤牛排", description="外焦里嫩，汁水充足", price=158.0, rating=4.7, category="烤肉", image="https://images.unsplash.com/photo-1544025162-d76694265947?w=500"),
    Food(name="烤全羊", description="外酥里嫩，香味浓郁", price=888.0, rating=4.9, category="烤肉", image="https://images.unsplash.com/photo-1603073877326-20b8f1f7e9d6?w=500"),
    
    # 面食类 (8条)
    Food(name="兰州拉面", description="汤清面白，味道鲜美", price=28.0, rating=4.6, category="面食", image="https://images.unsplash.com/photo-1582878826629-29b7ad1cdc43?w=500"),
    Food(name="重庆小面", description="麻辣鲜香，面条劲道", price=18.0, rating=4.5, category="面食", image="https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=500"),
    Food(name="武汉热干面", description="芝麻酱香浓，口感独特", price=15.0, rating=4.4, category="面食", image="https://images.unsplash.com/photo-1612927601601-6638404737ce?w=500"),
    Food(name="山西刀削面", description="面条厚薄均匀，口感筋道", price=22.0, rating=4.3, category="面食", image="https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=500"),
    Food(name="四川担担面", description="麻辣鲜香，回味悠长", price=25.0, rating=4.7, category="面食", image="https://images.unsplash.com/photo-1612929633738-8fe44f7ec841?w=500"),
    Food(name="北京炸酱面", description="酱香浓郁，配菜丰富", price=32.0, rating=4.5, category="面食", image="https://images.unsplash.com/photo-1617093727343-374698b1b08d?w=500"),
    Food(name="陕西臊子面", description="酸辣爽口，面条光滑", price=20.0, rating=4.4, category="面食", image="https://images.unsplash.com/photo-1612929633738-8fe44f7ec841?w=500"),
    Food(name="河南烩面", description="汤浓味美，面条宽厚", price=26.0, rating=4.6, category="面食", image="https://images.unsplash.com/photo-1582878826629-29b7ad1cdc43?w=500"),
    
    # 火锅类 (6条)
    Food(name="四川火锅", description="麻辣鲜香，回味无穷", price=128.0, rating=4.9, category="火锅", image="https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=500"),
    Food(name="成都串串香", description="麻辣爽口，食材新鲜", price=58.0, rating=4.6, category="火锅", image="https://images.unsplash.com/photo-1534422298391-e4f8c172dddb?w=500"),
    Food(name="重庆老火锅", description="麻辣浓香，地道风味", price=138.0, rating=4.8, category="火锅", image="https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=500"),
    Food(name="北京铜锅涮肉", description="清汤锅底，羊肉鲜嫩", price=168.0, rating=4.7, category="火锅", image="https://images.unsplash.com/photo-1569050467447-ce54b3bbc37d?w=500"),
    Food(name="潮汕牛肉火锅", description="牛肉新鲜，汤底清甜", price=148.0, rating=4.8, category="火锅", image="https://images.unsplash.com/photo-1534422298391-e4f8c172dddb?w=500"),
    Food(name="云南菌菇火锅", description="菌香浓郁，营养丰富", price=98.0, rating=4.5, category="火锅", image="https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=500"),
    
    # 点心类 (7条)
    Food(name="广式早茶", description="精致点心，品种丰富", price=68.0, rating=4.7, category="点心", image="https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=500"),
    Food(name="上海小笼包", description="皮薄汁多，鲜美无比", price=32.0, rating=4.8, category="点心", image="https://images.unsplash.com/photo-1496116218417-1a781b1c416c?w=500"),
    Food(name="天津狗不理包子", description="皮薄馅大，口感松软", price=38.0, rating=4.4, category="点心", image="https://images.unsplash.com/photo-1496116218417-1a781b1c416c?w=500"),
    Food(name="杭州小笼汤包", description="汁多味美，皮薄馅嫩", price=35.0, rating=4.6, category="点心", image="https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=500"),
    Food(name="广东虾饺", description="晶莹剔透，鲜虾饱满", price=42.0, rating=4.7, category="点心", image="https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=500"),
    Food(name="烧麦", description="皮薄馅嫩，香气四溢", price=28.0, rating=4.5, category="点心", image="https://images.unsplash.com/photo-1496116218417-1a781b1c416c?w=500"),
    Food(name="糯米烧卖", description="糯米香糯，肉馅鲜美", price=25.0, rating=4.4, category="点心", image="https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=500"),
    
    # 小吃类 (6条)
    Food(name="西安肉夹馍", description="外酥里嫩，肉香四溢", price=15.0, rating=4.4, category="小吃", image="https://images.unsplash.com/photo-1559847844-5315695dadae?w=500"),
    Food(name="煎饼果子", description="外脆里嫩，酱料丰富", price=12.0, rating=4.3, category="小吃", image="https://images.unsplash.com/photo-1568254183919-78a4f43a2877?w=500"),
    Food(name="臭豆腐", description="外酥里嫩，臭香独特", price=18.0, rating=4.2, category="小吃", image="https://images.unsplash.com/photo-1603073877326-20b8f1f7e9d6?w=500"),
    Food(name="长沙糖油粑粑", description="外酥内软，甜而不腻", price=10.0, rating=4.5, category="小吃", image="https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=500"),
    Food(name="老北京炒肝", description="汤汁浓稠，肥而不腻", price=22.0, rating=4.3, category="小吃", image="https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?w=500"),
    Food(name="南京鸭血粉丝汤", description="鲜香味美，营养丰富", price=25.0, rating=4.6, category="小吃", image="https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=500"),
    
    # 川菜类 (4条)
    Food(name="麻婆豆腐", description="麻辣鲜香，豆腐嫩滑", price=38.0, rating=4.7, category="川菜", image="https://images.unsplash.com/photo-1574484284002-952d92456975?w=500"),
    Food(name="宫保鸡丁", description="外酥里嫩，酸甜适中", price=48.0, rating=4.6, category="川菜", image="https://images.unsplash.com/photo-1603073877326-20b8f1f7e9d6?w=500"),
    Food(name="水煮鱼", description="麻辣鲜香，鱼肉嫩滑", price=88.0, rating=4.8, category="川菜", image="https://images.unsplash.com/photo-1534422298391-e4f8c172dddb?w=500"),
    Food(name="回锅肉", description="肥而不腻，香辣可口", price=58.0, rating=4.5, category="川菜", image="https://images.unsplash.com/photo-1569050467447-ce54b3bbc37d?w=500"),
    
    # 粤菜类 (2条)
    Food(name="白切鸡", description="皮爽肉滑，原汁原味", price=78.0, rating=4.6, category="粤菜", image="https://images.unsplash.com/photo-1598103442097-8b74394b95c6?w=500"),
    Food(name="蜜汁叉烧", description="色泽红亮，甜而不腻", price=68.0, rating=4.7, category="粤菜", image="https://images.unsplash.com/photo-1529692236671-f1f6cf9683ba?w=500"),
    
    # 湘菜类 (2条)
    Food(name="剁椒鱼头", description="鲜辣适口，肉质细嫩", price=98.0, rating=4.8, category="湘菜", image="https://images.unsplash.com/photo-1534422298391-e4f8c172dddb?w=500"),
    Food(name="毛氏红烧肉", description="色泽红亮，肥而不腻", price=88.0, rating=4.7, category="湘菜", image="https://images.unsplash.com/photo-1544025162-d76694265947?w=500"),
]

for food in foods:
    db.add(food)

db.commit()
print(f"✅ 已添加 {len(foods)} 个美食")

# 显示分类统计
from collections import Counter
categories = [food.category for food in foods]
category_counts = Counter(categories)
print("\n📊 分类统计：")
for category, count in category_counts.items():
    print(f"   {category}: {count}条")

db.close()
print("\n🎉 数据初始化完成！")
