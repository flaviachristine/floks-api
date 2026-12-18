from fastapi import HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import hash_password, create_token, verify_password
from app.models import User
from app.schemas.auth import RegisterRequest, AuthResponse, LoginRequest


def register(db: Session, data: RegisterRequest) -> AuthResponse:

    existing = db.scalar(select(User).where(User.email == data.email))

    if existing:
        raise HTTPException(status_code=409, detail="Email already registered")

    user = User(
        name=data.name,
        email=data.email,
        password_hash=hash_password(data.password)
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return AuthResponse(token=create_token(user.id), name=user.name, email=user.email)

def login(db: Session, data: LoginRequest) -> AuthResponse:
    user = db.scalar(select(User).where(User.email == data.email))

    if not user or not verify_password(data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Email or password invalid")

    return AuthResponse(token=create_token(user.id), name=user.name, email=user.email)