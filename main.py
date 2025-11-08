"""
FastAPI Backend with JWT Authentication and Bilingual Product Support
"""
from fastapi import FastAPI, Depends, HTTPException, status, Header
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from datetime import timedelta

from models import LoginRequest, TokenResponse, ProductResponse, ProductsListResponse, UserInfo
from auth import authenticate_user, create_access_token, get_current_user, ACCESS_TOKEN_EXPIRE_MINUTES
from mock_data import MOCK_PRODUCTS

app = FastAPI(
    title="Chef App API",
    description="FastAPI backend with JWT authentication and bilingual product support",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_language(accept_language: Optional[str] = Header(None, alias="Accept-Language")) -> str:
    """Extract language from Accept-Language header, default to 'en'"""
    if accept_language:
        # Parse Accept-Language header (e.g., "ar,en;q=0.9" or "en")
        lang = accept_language.split(",")[0].split(";")[0].strip().lower()
        if lang in ["ar", "en"]:
            return lang
    return "en"  # Default to English


def get_localized_product(product: dict, lang: str) -> dict:
    """Get localized product based on language header - returns only the selected language"""
    return {
        "id": product["id"],
        "name": product["name"].get(lang, product["name"]["en"]),  # Get value for selected language
        "description": product["description"].get(lang, product["description"]["en"]),  # Get value for selected language
        "price": product["price"],
        "category": product["category"].get(lang, product["category"]["en"]),  # Get value for selected language
        "image": product["image"]
    }


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Chef App API",
        "endpoints": {
            "login": "/login",
            "products": "/products",
            "product_by_id": "/products/{id}",
            "current_user": "/me"
        }
    }


@app.post("/login", response_model=TokenResponse)
async def login(login_data: LoginRequest):
    """
    Login endpoint - Authenticate user and return JWT token
    
    Use one of the 10 mock accounts:
    - admin/admin123
    - chef1/chef123
    - chef2/chef123
    - user1/user123
    - user2/user123
    - user3/user123
    - user4/user123
    - user5/user123
    - user6/user123
    - user7/user123
    """
    user = authenticate_user(login_data.username, login_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["username"]}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}


@app.get("/me", response_model=UserInfo)
async def get_current_user_info(current_user: dict = Depends(get_current_user)):
    """
    Get current authenticated user information
    
    **Requires authentication** - Click the "Authorize" button above and enter your JWT token
    """
    return {
        "id": current_user["id"],
        "username": current_user["username"],
        "email": current_user["email"]
    }


@app.get("/products", response_model=ProductsListResponse)
async def get_products(
    lang: str = Depends(get_language),
    current_user: dict = Depends(get_current_user)
):
    """
    Get all products (requires JWT authentication)
    
    **Requires authentication** - Click the "Authorize" button above and enter your JWT token
    
    Language support:
    - Set Accept-Language header to "ar" for Arabic
    - Set Accept-Language header to "en" for English (default)
    """
    localized_products = [
        get_localized_product(product, lang) for product in MOCK_PRODUCTS
    ]
    return {
        "products": localized_products,
        "total": len(localized_products)
    }


@app.get("/products/{product_id}", response_model=ProductResponse)
async def get_product_by_id(
    product_id: int,
    lang: str = Depends(get_language),
    current_user: dict = Depends(get_current_user)
):
    """
    Get product by ID (requires JWT authentication)
    
    **Requires authentication** - Click the "Authorize" button above and enter your JWT token
    
    Language support:
    - Set Accept-Language header to "ar" for Arabic
    - Set Accept-Language header to "en" for English (default)
    """
    product = next((p for p in MOCK_PRODUCTS if p["id"] == product_id), None)
    if not product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
    
    localized_product = get_localized_product(product, lang)
    return localized_product


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

