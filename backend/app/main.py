from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.endpoints import auth, foods, reviews
from app.core.config import settings

app = FastAPI(title=settings.PROJECT_NAME)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix="/api/auth", tags=["认证"])
app.include_router(foods.router, prefix="/api/foods", tags=["美食"])
app.include_router(reviews.router, prefix="/api/reviews", tags=["评论"])

@app.get("/")
def root():
    return {"message": "美食推荐系统 API"}
