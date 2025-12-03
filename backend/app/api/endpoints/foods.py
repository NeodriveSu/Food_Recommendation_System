from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.models import Food
from app.schemas.schemas import FoodResponse

router = APIRouter()

@router.get("/", response_model=List[FoodResponse])
def get_foods(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    foods = db.query(Food).offset(skip).limit(limit).all()
    return foods

@router.get("/{food_id}", response_model=FoodResponse)
def get_food(food_id: int, db: Session = Depends(get_db)):
    food = db.query(Food).filter(Food.id == food_id).first()
    if not food:
        raise HTTPException(status_code=404, detail="美食不存在")
    return food

@router.get("/search", response_model=List[FoodResponse])
def search_foods(keyword: str, db: Session = Depends(get_db)):
    foods = db.query(Food).filter(Food.name.contains(keyword)).all()
    return foods
