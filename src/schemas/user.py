from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
from src.domain.user import UserRole

# Cadastro de usuário


class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    full_name: str = Field(min_length=3, max_length=255)
    role: UserRole = UserRole.MEMBER

    class Config:
        from_attributes = True

# Login de usuário


class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Resposta de usuário (sem senha)


class UserRead(BaseModel):
    id: int
    email: EmailStr
    full_name: str
    role: UserRole
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

# Token de autenticação


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    email: Optional[str] = None
