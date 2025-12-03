"""
美食数据库模型
"""
from sqlalchemy import Column, Integer, String, Text, Float, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from app.core.database import Base


class Food(Base):
    __tablename__ = "foods"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False, index=True)
    category = Column(String(50), index=True)
    description = Column(Text)
    cuisine_type = Column(String(50))
    price_range = Column(String(20))
    calories = Column(Float)
    image_url = Column(String(500))
    rating_avg = Column(Float, default=0.0)
    review_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 关系
    reviews = relationship("Review", back_populates="food", cascade="all, delete-orphan")