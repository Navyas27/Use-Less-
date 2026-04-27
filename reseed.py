import os
from backend.app.database import engine, SessionLocal, Base
# Import all models so metadata knows about them
from backend.app.models import User, Product, Rental, WalletTransaction, Chat, Message, Review
from backend.app.utils.seed import seed

def reseed_database():
    print("Dropping and recreating database tables...")
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        print("Seeding new data...")
        seed(db)
        print("Database reseeded successfully with realistic images!")
    finally:
        db.close()

if __name__ == "__main__":
    reseed_database()
