from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "美食推荐系统"
    DATABASE_URL: str = "sqlite:///./food_recommend.db"
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

settings = Settings()
