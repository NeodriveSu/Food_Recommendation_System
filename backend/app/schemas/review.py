"""
评论 Pydantic Schema
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ReviewBase(BaseModel):
    food_id: int
    rating: float = Field(..., ge=1, le=5)
    comment: Optional[str] = None


class ReviewCreate(ReviewBase):
    pass


class ReviewUpdate(BaseModel):
    rating: Optional[float] = Field(None, ge=1, le=5)
    comment: Optional[str] = None


class ReviewInDB(ReviewBase):
    id: int
    user_id: int
    sentiment: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class Review(ReviewInDB):
    pass