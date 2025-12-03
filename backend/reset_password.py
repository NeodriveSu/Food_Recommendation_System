from passlib.context import CryptContext
from sqlalchemy import create_engine, text

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
engine = create_engine("sqlite:///./food_system.db")

# 重新哈希密码
new_password_hash = pwd_context.hash("000000")

with engine.connect() as conn:
    conn.execute(text("UPDATE users SET password = :pwd WHERE username = 'iiiiii'"), 
                 {"pwd": new_password_hash})
    conn.commit()
    print("✅ 密码已重置为: 000000")
