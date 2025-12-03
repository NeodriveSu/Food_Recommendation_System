from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from app.core.database import get_db
from app.models.models import Review
from app.schemas.schemas import ReviewCreate, ReviewResponse
from app.api.endpoints.auth import oauth2_scheme

router = APIRouter()

@router.post("/", response_model=ReviewResponse)
def create_review(review: ReviewCreate, token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    # 简化版：实际需要从 token 获取 user_id
    db_review = Review(**review.dict(), user_id=1)
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review

@router.get("/food/{food_id}", response_model=List[ReviewResponse])
def get_reviews(food_id: int, db: Session = Depends(get_db)):
    return db.query(Review).filter(Review.food_id == food_id).all()
