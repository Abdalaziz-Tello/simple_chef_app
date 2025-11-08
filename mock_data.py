"""
Mock data for products and users
"""
from typing import Dict, List

# Mock user accounts (10 users)
MOCK_USERS = [
    {"id": 1, "username": "admin", "password": "admin123", "email": "admin@chef.com"},
    {"id": 2, "username": "chef1", "password": "chef123", "email": "chef1@chef.com"},
    {"id": 3, "username": "chef2", "password": "chef123", "email": "chef2@chef.com"},
    {"id": 4, "username": "user1", "password": "user123", "email": "user1@chef.com"},
    {"id": 5, "username": "user2", "password": "user123", "email": "user2@chef.com"},
    {"id": 6, "username": "user3", "password": "user123", "email": "user3@chef.com"},
    {"id": 7, "username": "user4", "password": "user123", "email": "user4@chef.com"},
    {"id": 8, "username": "user5", "password": "user123", "email": "user5@chef.com"},
    {"id": 9, "username": "user6", "password": "user123", "email": "user6@chef.com"},
    {"id": 10, "username": "user7", "password": "user123", "email": "user7@chef.com"},
]

# Mock products with Arabic and English translations
MOCK_PRODUCTS = [
    {
        "id": 1,
        "name": {
            "en": "Grilled Chicken",
            "ar": "دجاج مشوي"
        },
        "description": {
            "en": "Tender grilled chicken with herbs and spices",
            "ar": "دجاج مشوي طري مع الأعشاب والبهارات"
        },
        "price": 25.99,
        "category": {
            "en": "Main Course",
            "ar": "طبق رئيسي"
        },
        "image": "https://images.unsplash.com/photo-1604503468506-a8da13d82791?w=800&h=600&fit=crop"
    },
    {
        "id": 2,
        "name": {
            "en": "Beef Steak",
            "ar": "ستيك لحم بقري"
        },
        "description": {
            "en": "Premium beef steak cooked to perfection",
            "ar": "ستيك لحم بقري فاخر مطبوخ بإتقان"
        },
        "price": 45.99,
        "category": {
            "en": "Main Course",
            "ar": "طبق رئيسي"
        },
        "image": "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=800&h=600&fit=crop"
    },
    {
        "id": 3,
        "name": {
            "en": "Caesar Salad",
            "ar": "سلطة قيصر"
        },
        "description": {
            "en": "Fresh romaine lettuce with caesar dressing",
            "ar": "خس روماني طازج مع صلصة قيصر"
        },
        "price": 12.99,
        "category": {
            "en": "Salad",
            "ar": "سلطة"
        },
        "image": "https://images.unsplash.com/photo-1546793665-c74683f339c1?w=800&h=600&fit=crop"
    },
    {
        "id": 4,
        "name": {
            "en": "Pasta Carbonara",
            "ar": "باستا كاربونارا"
        },
        "description": {
            "en": "Creamy pasta with bacon and parmesan cheese",
            "ar": "باستا كريمية مع لحم مقدد وجبن بارميزان"
        },
        "price": 18.99,
        "category": {
            "en": "Main Course",
            "ar": "طبق رئيسي"
        },
        "image": "https://images.unsplash.com/photo-1621996346565-e3dbc646d9a9?w=800&h=600&fit=crop"
    },
    {
        "id": 5,
        "name": {
            "en": "Chocolate Cake",
            "ar": "كعكة الشوكولاتة"
        },
        "description": {
            "en": "Rich chocolate cake with vanilla frosting",
            "ar": "كعكة شوكولاتة غنية مع صقيع الفانيليا"
        },
        "price": 15.99,
        "category": {
            "en": "Dessert",
            "ar": "حلوى"
        },
        "image": "https://images.unsplash.com/photo-1578985545062-69928b1d9587?w=800&h=600&fit=crop"
    },
    {
        "id": 6,
        "name": {
            "en": "Fish and Chips",
            "ar": "سمك ورقائق البطاطس"
        },
        "description": {
            "en": "Crispy fried fish with golden chips",
            "ar": "سمك مقلي مقرمش مع رقائق البطاطس الذهبية"
        },
        "price": 22.99,
        "category": {
            "en": "Main Course",
            "ar": "طبق رئيسي"
        },
        "image": "https://images.unsplash.com/photo-1559339352-11d035aa65de?w=800&h=600&fit=crop"
    },
    {
        "id": 7,
        "name": {
            "en": "Mushroom Risotto",
            "ar": "ريزوتو الفطر"
        },
        "description": {
            "en": "Creamy Italian risotto with fresh mushrooms",
            "ar": "ريزوتو إيطالي كريمي مع فطر طازج"
        },
        "price": 19.99,
        "category": {
            "en": "Main Course",
            "ar": "طبق رئيسي"
        },
        "image": "https://images.unsplash.com/photo-1574894709920-11b28e7367e3?w=800&h=600&fit=crop"
    },
    {
        "id": 8,
        "name": {
            "en": "Tiramisu",
            "ar": "تيراميسو"
        },
        "description": {
            "en": "Classic Italian dessert with coffee and mascarpone",
            "ar": "حلوى إيطالية كلاسيكية مع القهوة وال mascarpone"
        },
        "price": 14.99,
        "category": {
            "en": "Dessert",
            "ar": "حلوى"
        },
        "image": "https://images.unsplash.com/photo-1571877227200-a0d98ea607e9?w=800&h=600&fit=crop"
    },
    {
        "id": 9,
        "name": {
            "en": "Greek Salad",
            "ar": "سلطة يونانية"
        },
        "description": {
            "en": "Fresh vegetables with feta cheese and olives",
            "ar": "خضروات طازجة مع جبنة الفيتا والزيتون"
        },
        "price": 13.99,
        "category": {
            "en": "Salad",
            "ar": "سلطة"
        },
        "image": "https://images.unsplash.com/photo-1546793665-c74683f339c1?w=800&h=600&fit=crop"
    },
    {
        "id": 10,
        "name": {
            "en": "Lamb Kebab",
            "ar": "كباب لحم الضأن"
        },
        "description": {
            "en": "Tender lamb kebab with Middle Eastern spices",
            "ar": "كباب لحم ضأن طري مع بهارات شرق أوسطية"
        },
        "price": 28.99,
        "category": {
            "en": "Main Course",
            "ar": "طبق رئيسي"
        },
        "image": "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=800&h=600&fit=crop"
    }
]

