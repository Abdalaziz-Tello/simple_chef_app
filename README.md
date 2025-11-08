# Chef App API

FastAPI backend with JWT authentication and bilingual product support (Arabic and English).

## Features

- JWT-based authentication
- 10 mock user accounts for testing
- Bilingual product data (Arabic and English)
- Protected product endpoints
- Language support via Accept-Language header

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Server

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`

API documentation:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Mock User Accounts

You can login with any of these 10 accounts:

1. `admin` / `admin123`
2. `chef1` / `chef123`
3. `chef2` / `chef123`
4. `user1` / `user123`
5. `user2` / `user123`
6. `user3` / `user123`
7. `user4` / `user123`
8. `user5` / `user123`
9. `user6` / `user123`
10. `user7` / `user123`

## API Endpoints

### 1. Login
**POST** `/login`

Request body:
```json
{
  "username": "admin",
  "password": "admin123"
}
```

Response:
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "token_type": "bearer"
}
```

### 2. Get Current User
**GET** `/me`

Headers:
```
Authorization: Bearer <token>
```

### 3. Get All Products
**GET** `/products`

Headers:
```
Authorization: Bearer <token>
Accept-Language: ar  (for Arabic) or en (for English, default)
```

### 4. Get Product by ID
**GET** `/products/{product_id}`

Headers:
```
Authorization: Bearer <token>
Accept-Language: ar  (for Arabic) or en (for English, default)
```

## Example Usage

### 1. Login
```bash
curl -X POST "http://localhost:8000/login" \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

### 2. Get Products (English)
```bash
curl -X GET "http://localhost:8000/products" \
  -H "Authorization: Bearer <your_token>" \
  -H "Accept-Language: en"
```

### 3. Get Products (Arabic)
```bash
curl -X GET "http://localhost:8000/products" \
  -H "Authorization: Bearer <your_token>" \
  -H "Accept-Language: ar"
```

## Project Structure

```
chef_app/
├── main.py           # FastAPI application
├── auth.py           # JWT authentication utilities
├── models.py         # Pydantic models
├── mock_data.py      # Mock products and users data
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

