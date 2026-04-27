import os
from pydantic_settings import BaseSettings

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# On Vercel, use /tmp which is the only writable directory
IS_VERCEL = os.environ.get("VERCEL", False)

class Settings(BaseSettings):
    DATABASE_URL: str = (
        "sqlite:////tmp/useless.db" if IS_VERCEL
        else f"sqlite:///{os.path.join(BASE_DIR, 'useless.db')}"
    )
    REDIS_URL: str = "redis://localhost:6379"
    SECRET_KEY: str = "dev_secret_key_change_in_production_min_32_chars!!"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10080  # 7 days

    GOOGLE_CLIENT_ID: str = ""
    GOOGLE_CLIENT_SECRET: str = ""
    GOOGLE_REDIRECT_URI: str = "http://localhost:8000/api/auth/google/callback"

    FRONTEND_URL: str = "http://localhost:5173"
    UPLOAD_DIR: str = "/tmp/uploads" if IS_VERCEL else "uploads"

    PENALTY_PER_DAY: float = 50.0  # ₹50/day overdue

    class Config:
        env_file = ".env"


settings = Settings()
