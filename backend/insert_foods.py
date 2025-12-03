import sqlite3

# 连接数据库
conn = sqlite3.connect('food_recommend.db')
cursor = conn.cursor()

# 创建 foods 表（如果不存在）
cursor.execute('''
CREATE TABLE IF NOT EXISTS foods (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    description TEXT,
    price REAL,
    image TEXT,
    category TEXT,
    rating REAL
)
''')

# 20条真实美食数据
foods = [
    ("宫保鸡丁", "经典川菜，鸡肉鲜嫩，花生酥脆，酸甜微辣", 38.0, "gongbao.jpg", "川菜", 4.8),
    ("北京烤鸭", "皮脆肉嫩，配荷叶饼和甜面酱，京城名菜", 128.0, "kaoya.jpg", "京菜", 4.9),
    ("麻婆豆腐", "麻辣鲜香，豆腐嫩滑，川菜代表作", 28.0, "mapo.jpg", "川菜", 4.7),
    ("红烧肉", "色泽红亮，肥而不腻，入口即化", 45.0, "hongshao.jpg", "家常菜", 4.8),
    ("西湖醋鱼", "杭州名菜，鱼肉鲜美，酸甜可口", 68.0, "cuyu.jpg", "浙菜", 4.6),
    ("小笼包", "皮薄馅嫩，汤汁鲜美，上海特色小吃", 25.0, "xiaolongbao.jpg", "小吃", 4.9),
    ("水煮鱼", "鱼片滑嫩，麻辣鲜香，川菜经典", 58.0, "shuizhuyu.jpg", "川菜", 4.7),
    ("东坡肉", "杭州名菜，肥瘦相间，软糯香甜", 48.0, "dongpo.jpg", "浙菜", 4.8),
    ("糖醋排骨", "酸甜适口，外酥里嫩，老少皆宜", 42.0, "tangcu.jpg", "家常菜", 4.7),
    ("鱼香肉丝", "酸甜咸辣，下饭神器，川菜名菜", 32.0, "yuxiang.jpg", "川菜", 4.6),
    ("佛跳墙", "福建名菜，食材丰富，汤浓味醇", 188.0, "fotiao.jpg", "闽菜", 4.9),
    ("叫花鸡", "外焦里嫩，香气扑鼻，江南名菜", 88.0, "jiaohua.jpg", "苏菜", 4.8),
    ("剁椒鱼头", "鱼肉细嫩，剁椒鲜辣，湘菜代表", 78.0, "duojiao.jpg", "湘菜", 4.7),
    ("扬州炒饭", "粒粒分明，配料丰富，经典主食", 28.0, "chaofan.jpg", "主食", 4.6),
    ("酸菜鱼", "鱼肉滑嫩，酸辣开胃，川菜特色", 58.0, "suancai.jpg", "川菜", 4.8),
    ("狮子头", "肉质鲜嫩，肥而不腻，淮扬名菜", 52.0, "shizi.jpg", "苏菜", 4.7),
    ("干锅牛蛙", "肉质Q弹，香辣过瘾，特色菜品", 68.0, "niuwa.jpg", "川菜", 4.6),
    ("清蒸鲈鱼", "鱼肉鲜嫩，原汁原味，粤菜精品", 78.0, "luyu.jpg", "粤菜", 4.9),
    ("担担面", "面条劲道，麻辣鲜香，成都小吃", 18.0, "dandan.jpg", "小吃", 4.7),
    ("芙蓉虾仁", "虾仁鲜嫩，口感清淡，粤菜经典", 88.0, "furong.jpg", "粤菜", 4.8)
]

# 清空旧数据
cursor.execute("DELETE FROM foods")

# 插入数据
cursor.executemany('''
    INSERT INTO foods (name, description, price, image, category, rating)
    VALUES (?, ?, ?, ?, ?, ?)
''', foods)

conn.commit()
print(f"✅ 成功插入 {len(foods)} 条美食数据！")
conn.close()
