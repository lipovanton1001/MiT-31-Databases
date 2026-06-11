import sys
sys.stdout.reconfigure(encoding="utf-8")
import redis

# Підключення до локального сервера Redis
r = redis.Redis(host='localhost', port=6379, decode_responses=True)

# 1. Збільшення лічильника
r.incr('my_python_counter')
counter_value = r.get('my_python_counter')
print(f"Поточне значення лічильника: {counter_value}")

# 2. Зчитування списку задач
r.lpush('my_python_tasks', 'Task A', 'Task B')
tasks = r.lrange('my_python_tasks', 0, -1)
print(f"Список задач у базі: {tasks}")

# 3. Публікація повідомлення
r.publish('notifications_channel', 'Повідомлення з Python скрипта!')
print("Повідомлення успішно опубліковано.")