from app.core.database import engine, Base
from app.models.models import User, Food, Review

print("创建数据库表...")
Base.metadata.create_all(bind=engine)
print("✅ 数据库表创建成功！")
