from sqlalchemy import create_engine, text
engine = create_engine("sqlite:///./food_system.db")
with engine.connect() as conn:
    result = conn.execute(text("SELECT * FROM users"))
    print("\n数据库中的所有用户:")
    for row in result:
        print(f"ID: {row[0]}, 用户名: {row[1]}, 密码哈希: {row[2][:20]}...")
