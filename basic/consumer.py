# consumer.py
from kafka import KafkaConsumer

# connect to Kafka broker and subscribe to 'test'
consumer = KafkaConsumer(
    "test",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",  # start from earliest messages
    group_id="my-group"            # consumer group id
)

print("📩 Waiting for messages...")

# continuously listen
for message in consumer:
    print(f"✅ Received: {message.value.decode()}")
