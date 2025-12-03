"""
美食 CRUD 操作
"""
from typing import List, Optional
from sqlalchemy.orm import Session

from app.models.food import Food
from app.schemas.food import FoodCreate, FoodUpdate


def get_food(db: Session, food_id: int) -> Optional[Food]:
    """获取单个美食"""
    return db.query(Food).filter(Food.id == food_id).first()


def get_foods(db: Session, skip: int = 0, limit: int = 100) -> List[Food]:
    """获取美食列表"""
    return db.query(Food).offset(skip).limit(limit).all()


def create_food(db: Session, food: FoodCreate) -> Food:
    """创建美食"""
    db_food = Food(**food.dict())
    db.add(db_food)
    db.commit()
    db.refresh(db_food)
    return db_food


def update_food(db: Session, food_id: int, food_update: FoodUpdate) -> Optional[Food]:
    """更新美食"""
    db_food = get_food(db, food_id)
    if not db_food:
        return None

    update_data = food_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_food, field, value)

    db.commit()
    db.refresh(db_food)
    return db_food


def delete_food(db: Session, food_id: int) -> bool:
    """删除美食"""
    db_food = get_food(db, food_id)
    if not db_food:
        return False

    db.delete(db_food)
    db.commit()
    return True