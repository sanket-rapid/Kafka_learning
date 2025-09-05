# producer_loop.py
import time
from kafka import KafkaProducer

# connect to Kafka broker
producer = KafkaProducer(bootstrap_servers="localhost:9092")

print("🚀 Producer started. Sending messages...")

# send messages every 2 seconds
i = 1
while True:
    message = f"Hello Kafka! Message {i}"
    producer.send("test", message.encode("utf-8"))
    print(f"✅ Sent: {message}")
    producer.flush()
    i += 1
    time.sleep(2)
