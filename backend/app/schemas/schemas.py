from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str

class FoodBase(BaseModel):
    name: str
    description: Optional[str] = None
    category: Optional[str] = None
    price: Optional[float] = None
    image: Optional[str] = None

class FoodResponse(FoodBase):
    id: int
    rating: float
    created_at: datetime
    class Config:
        from_attributes = True

class ReviewCreate(BaseModel):
    food_id: int
    rating: int
    comment: Optional[str] = None

class ReviewResponse(BaseModel):
    id: int
    user_id: int
    food_id: int
    rating: int
    comment: Optional[str]
    created_at: datetime
    class Config:
        from_attributes = True
