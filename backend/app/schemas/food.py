"""
美食 Pydantic Schema
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class FoodBase(BaseModel):
    name: str = Field(..., max_length=200)
    category: Optional[str] = None
    description: Optional[str] = None
    cuisine_type: Optional[str] = None
    price_range: Optional[str] = None
    calories: Optional[float] = None
    image_url: Optional[str] = None


class FoodCreate(FoodBase):
    pass


class FoodUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    cuisine_type: Optional[str] = None
    price_range: Optional[str] = None
    calories: Optional[float] = None
    image_url: Optional[str] = None


class FoodInDB(FoodBase):
    id: int
    rating_avg: float
    review_count: int
    created_at: datetime

    class Config:
        from_attributes = True


class Food(FoodInDB):
    pass