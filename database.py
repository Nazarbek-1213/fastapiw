from datetime import datetime

books = {
    1: {
        "title": "b",
        "description": "Yangi boshlovchilar uchun Python darsligi",
        "price": 45.0,
        "discount": 0.1,
        "tags": {"python", "dasturlash", "boshlang'ich"},
        "author": {"name": "Aziz Karimov", "bio": "10 yillik tajribaga ega dasturchi"},
        "published_at": datetime(2023, 3, 15, 10, 0),
    },
    2: {
        "title": "a",
        "description": None,
        "price": 60.0,
        "discount": None,
        "tags": {"python", "fastapi", "backend"},
        "author": {"name": "Dilnoza Rahimova", "bio": None},
        "published_at": datetime(2024, 7, 1, 9, 30),
    },
    3: {
        "title": "SQL va ma'lumotlar bazasi",
        "description": "PostgreSQL misolida relyatsion bazalar",
        "price": 38.5,
        "discount": 0.25,
        "tags": {"sql", "postgresql", "baza"},
        "author": {"name": "Aziz Karimov", "bio": "10 yillik tajribaga ega dasturchi"},
        "published_at": datetime(2022, 11, 20, 14, 0),
    },
    4: {
        "title": "Docker bilan tanishuv",
        "price": 30.0,
        "tags": {"docker", "devops"},
        "author": {"name": "Jasur Toshmatov", "bio": None},
        "published_at": datetime(2024, 1, 5, 12, 0),
    },
    5: {
        "title": "s",
        "description": "Versiya nazorati asoslari",
        "price": 25.0,
        "discount": 0.0,
        "tags": {"git", "github", "vositalar"},
        "author": {"name": "Malika Yusupova", "bio": "Open source ishtirokchisi"},
        "published_at": datetime(2021, 6, 10, 8, 0),
    },
}

users = {
    "aziz": {
        "username": "aziz",
        "email": "aziz@example.com",
        "full_name": "Aziz Karimov",
        "hashed_password": "supersecretaziz123",
    },
    "dilnoza": {
        "username": "dilnoza",
        "email": "dilnoza@example.com",
        "full_name": None,
        "hashed_password": "supersecretqwerty",
    },
}