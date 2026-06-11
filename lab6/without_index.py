from pymongo import MongoClient
import time

# Підключення до бази даних та вибір колекції
client = MongoClient("mongodb://localhost:27017")
db = client["performance_test"]
collection = db["sales"]

# Запис часу початку
start_time = time.time()

# Виконання запиту
results = list(collection.find({"category": "Electronics"}))

# Запис часу завершення
end_time = time.time()

# Вивід результатів
print(f"Time taken: {end_time - start_time:.6f} seconds")