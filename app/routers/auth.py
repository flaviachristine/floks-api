from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.deps import get_current_user
from app.models import User
from app.database import get_db
from app.schemas.auth import AuthResponse, RegisterRequest, LoginRequest
from app.services import auth_service

router = APIRouter(prefix="/api/auth", tags=["auth"])

@router.post("/register",response_model=AuthResponse, status_code=201)
def register(data: RegisterRequest, db: Session = Depends(get_db)):
    return auth_service.register(db, data)

@router.post("/login",response_model=AuthResponse, status_code=200)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    return auth_service.login(db, data)

@router.get("/me")
def me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email
    }