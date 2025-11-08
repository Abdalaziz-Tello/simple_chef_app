"""
Pydantic models for request/response validation
"""
from pydantic import BaseModel, EmailStr
from typing import Optional, Dict


class LoginRequest(BaseModel):
    username: str
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ProductResponse(BaseModel):
    id: int
    name: str  # Filtered based on Accept-Language header
    description: str  # Filtered based on Accept-Language header
    price: float
    category: str  # Filtered based on Accept-Language header
    image: str


class ProductsListResponse(BaseModel):
    products: list[ProductResponse]
    total: int


class UserInfo(BaseModel):
    id: int
    username: str
    email: str

