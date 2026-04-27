import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from starlette.middleware.sessions import SessionMiddleware
from .database import engine, Base
from .models import User, Product, Rental, WalletTransaction, Chat, Message, Review
from .routers import auth, users, products, rentals, wallet, chats, reviews
from .config import settings

# Create tables at import time — works in both local and Vercel serverless
Base.metadata.create_all(bind=engine)
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

app = FastAPI(title="Use(Less) API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=".*",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.add_middleware(SessionMiddleware, secret_key=settings.SECRET_KEY)

# Only mount /uploads if directory exists (gracefully skips on Vercel cold start)
if os.path.isdir(settings.UPLOAD_DIR):
    app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(products.router)
app.include_router(rentals.router)
app.include_router(wallet.router)
app.include_router(chats.router)
app.include_router(reviews.router)


@app.get("/health")
def health():
    return {"status": "ok", "service": "Use(Less) API"}


# Seed at import time so it fires on every Vercel cold start
def _seed():
    from .utils.seed import seed
    from .database import SessionLocal
    db = SessionLocal()
    try:
        seed(db)
    finally:
        db.close()

_seed()
