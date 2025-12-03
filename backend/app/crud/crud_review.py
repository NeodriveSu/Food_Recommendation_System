"""
评论 CRUD 操作
"""
from typing import List, Optional
from sqlalchemy.orm import Session

from app.models.review import Review
from app.schemas.review import ReviewCreate, ReviewUpdate


def get_review(db: Session, review_id: int) -> Optional[Review]:
    """获取单个评论"""
    return db.query(Review).filter(Review.id == review_id).first()


def get_reviews_by_food(db: Session, food_id: int) -> List[Review]:
    """获取某个美食的所有评论"""
    return db.query(Review).filter(Review.food_id == food_id).all()


def get_reviews_by_user(db: Session, user_id: int) -> List[Review]:
    """获取某个用户的所有评论"""
    return db.query(Review).filter(Review.user_id == user_id).all()


def create_review(db: Session, review: ReviewCreate, user_id: int) -> Review:
    """创建评论"""
    db_review = Review(**review.dict(), user_id=user_id)
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


def update_review(db: Session, review_id: int, review_update: ReviewUpdate) -> Optional[Review]:
    """更新评论"""
    db_review = get_review(db, review_id)
    if not db_review:
        return None

    update_data = review_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_review, field, value)

    db.commit()
    db.refresh(db_review)
    return db_review


def delete_review(db: Session, review_id: int) -> bool:
    """删除评论"""
    db_review = get_review(db, review_id)
    if not db_review:
        return False

    db.delete(db_review)
    db.commit()
    return True