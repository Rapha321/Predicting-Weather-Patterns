from kafka import KafkaConsumer
from pymongo import MongoClient
import json

# --------------------------
# Kafka Consumer
# --------------------------
KAFKA_BROKER = "localhost:9092"
TOPIC_NAME = "weather_stream"

consumer = KafkaConsumer(
    TOPIC_NAME,
    bootstrap_servers=KAFKA_BROKER,
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    auto_offset_reset="earliest",
    enable_auto_commit=True
)

# --------------------------
# MongoDB Setup
# --------------------------
MONGO_URI = "mongodb://localhost:27017"
client = MongoClient(MONGO_URI)
db = client.weather_db
collection = db.weather_data

# --------------------------
# Consume and store
# --------------------------
for message in consumer:
    data = message.value
    if data:  # only insert if data is not empty
        collection.insert_one(data)
        print(f"Inserted into MongoDB: {data}")
