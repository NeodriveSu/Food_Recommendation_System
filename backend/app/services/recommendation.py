"""
推荐服务（示例）
"""
from typing import List
from sqlalchemy.orm import Session

from app.models.food import Food
from app.models.review import Review


class RecommendationService:
    """推荐系统服务"""

    @staticmethod
    def get_popular_foods(db: Session, limit: int = 10) -> List[Food]:
        """获取热门美食"""
        return db.query(Food).order_by(Food.rating_avg.desc()).limit(limit).all()

    @staticmethod
    def get_user_recommendations(db: Session, user_id: int, limit: int = 10) -> List[Food]:
        """基于用户的推荐（示例，需要实现推荐算法）"""
        # TODO: 实现协同过滤或其他推荐算法
        return db.query(Food).limit(limit).all()