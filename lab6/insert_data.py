from pymongo import MongoClient
import random
import datetime

# Підключення до MongoDB
client = MongoClient("mongodb://localhost:27017")
db = client["performance_test"]
collection = db["sales"]

# Масив з категоріями товарів
categories = ["Electronics", "Clothing", "Books", "Home", "Sports"]

# Генерація 100 000 документів
documents = [
    {
        "customer_id": random.randint(1, 1000),
        "category": random.choice(categories),
        "amount": random.uniform(5, 500),
        "timestamp": datetime.datetime(2024, random.randint(1, 12), random.randint(1, 28))
    }
    for _ in range(100000)
]

collection.insert_many(documents)
print("100 000 документів успішно вставлено у колекцію sales!")