from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from pydantic import BaseModel, EmailStr
from ..database import get_db
from ..models.user import User
from ..schemas.user import UserOut
from ..utils.auth import create_access_token
from ..config import settings

router = APIRouter(prefix="/api/auth", tags=["auth"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ─── Schemas ────────────────────────────────────────────────────────────────

class RegisterRequest(BaseModel):
    name: str
    email: EmailStr
    password: str


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class AuthResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserOut


# ─── Helpers ────────────────────────────────────────────────────────────────

def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


# ─── Endpoints ───────────────────────────────────────────────────────────────

@router.post("/register", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
def register(body: RegisterRequest, db: Session = Depends(get_db)):
    """Create a new account with email + password."""
    if db.query(User).filter(User.email == body.email).first():
        raise HTTPException(status_code=409, detail="Email already registered. Please sign in instead.")

    user = User(
        email=body.email,
        name=body.name,
        location=body.location if hasattr(body, 'location') else None,
        password_hash=hash_password(body.password),
        wallet_balance=500.0,   # ₹500 welcome bonus
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_access_token(data={"sub": str(user.id)})
    return AuthResponse(access_token=token, user=UserOut.model_validate(user))


@router.post("/login", response_model=AuthResponse)
def login(body: LoginRequest, db: Session = Depends(get_db)):
    """Sign in with email + password."""
    user = db.query(User).filter(User.email == body.email).first()

    if not user:
        raise HTTPException(status_code=401, detail="No account found with that email.")

    # Allow demo-login users (no password set) to log in by setting a password
    if not user.password_hash:
        raise HTTPException(
            status_code=401,
            detail="This account was created without a password. Please register a new account or contact support."
        )

    if not verify_password(body.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Incorrect password.")

    token = create_access_token(data={"sub": str(user.id)})
    return AuthResponse(access_token=token, user=UserOut.model_validate(user))


@router.post("/demo-login")
def demo_login(name: str, email: str, location: str | None = None, db: Session = Depends(get_db)):
    """Quick demo login — no password needed (for testing)."""
    user = db.query(User).filter(User.email == email).first()
    if not user:
        user = User(email=email, name=name, location=location, wallet_balance=500.0)
        db.add(user)
        db.commit()
        db.refresh(user)
    elif location and not user.location:
        # Update existing demo user location if they didn't have one
        user.location = location
        db.commit()
        db.refresh(user)
    token = create_access_token(data={"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer", "user": UserOut.model_validate(user)}
