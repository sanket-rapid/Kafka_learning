# producer.py
from kafka import KafkaProducer

# connect to Kafka broker
producer = KafkaProducer(bootstrap_servers="localhost:9092")

# send message to 'test' topic
producer.send("test", b"Hello Kafka !")

print("✅ Message sent: Hello Kafka from Python!")

# force send and close
producer.flush()
producer.close()
