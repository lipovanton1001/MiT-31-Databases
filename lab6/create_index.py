from pymongo import MongoClient

# Підключення до бази даних та вибір колекції
client = MongoClient("mongodb://localhost:27017")
db = client["performance_test"]
collection = db["sales"]

# Створення індексу
collection.create_index("category")

print("Index created")