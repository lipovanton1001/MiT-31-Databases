import sys
sys.stdout.reconfigure(encoding="utf-8")
import redis
import time
import threading

# Підключення до локального сервера Redis (наприклад, через Docker)
# decode_responses=True автоматично конвертує байти у зручні рядки
r = redis.Redis(host='localhost', port=6379, decode_responses=True)

def demo_pubsub():
    print("--- Демонстрація Pub/Sub ---")
    
    # Функція для підписника, яка працюватиме у фоновому потоці
    def subscriber():
        pubsub = r.pubsub()
        pubsub.subscribe('lab8_news')
        print("[Підписник] Підписано на канал 'lab8_news'. Очікування повідомлень...")
        
        # Слухаємо канал
        for message in pubsub.listen():
            if message['type'] == 'message':
                print(f"[Підписник] Отримано: {message['data']}")
                if message['data'] == "STOP":
                    break

    # Запускаємо підписника у окремому потоці
    sub_thread = threading.Thread(target=subscriber)
    sub_thread.start()

    # Даємо підписнику півсекунди на підключення
    time.sleep(0.5) 

    # Публікуємо повідомлення у канал
    print("[Видавець] Публікація повідомлень...")
    r.publish('lab8_news', 'Привіт! Це тестове повідомлення №1.')
    time.sleep(1)
    r.publish('lab8_news', 'Redis Pub/Sub працює чудово!')
    time.sleep(1)
    r.publish('lab8_news', 'STOP') # Сигнал для завершення роботи підписника
    
    sub_thread.join()
    print("--- Pub/Sub завершено ---\n")

def demo_streams():
    print("--- Демонстрація Redis Streams ---")
    stream_name = "lab8_sensor_stream"
    
    # 1. Додавання даних у потік (аналог XADD)
    print("[Stream] Додавання даних сенсорів...")
    msg_id_1 = r.xadd(stream_name, {"sensor-id": "101", "temperature": "22.5", "humidity": "45"})
    msg_id_2 = r.xadd(stream_name, {"sensor-id": "102", "temperature": "23.1", "humidity": "42"})
    print(f"Додано записи з ID: {msg_id_1}, {msg_id_2}")
    
    # 2. Зчитування всіх даних з потоку (аналог XRANGE)
    print(f"\n[Stream] Зчитування всіх подій з потоку '{stream_name}':")
    messages = r.xrange(stream_name, min='-', max='+')
    for msg_id, data in messages:
        print(f"Подія ID: {msg_id} | Дані: {data}")
        
    print("--- Streams завершено ---")

if __name__ == "__main__":
    try:
        # Перевірка, чи живий сервер
        r.ping() 
        demo_pubsub()
        demo_streams()
    except redis.exceptions.ConnectionError:
        print("Помилка: Не вдалося підключитися до Redis. Переконайтеся, що Docker контейнер запущено на порту 6379.")