import time
import json
import requests
from kafka import KafkaProducer

# Kafka configuration
KAFKA_BROKER = "localhost:9092"
TOPIC_NAME = "weather_stream"

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BROKER,
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

# Location
LATITUDE = 43.7
LONGITUDE = -79.4

API_URL = (
    f"https://api.open-meteo.com/v1/forecast"
    f"?latitude={LATITUDE}&longitude={LONGITUDE}&current_weather=true"
)

def fetch_current_weather():
    try:
        response = requests.get(API_URL, timeout=5)
        data = response.json()
        return data.get("current_weather")
    except Exception as e:
        print(f"Error fetching weather: {e}")
        return None

def main(max_records=100, poll_interval=10):
    """
    Produce UNIQUE weather records to Kafka.
    A record is unique based on its 'time' field.
    """
    count = 0
    sent_timestamps = set()

    while count < max_records:
        record = fetch_current_weather()

        if record:
            ts = record.get("time")

            if ts not in sent_timestamps:
                producer.send(TOPIC_NAME, record)
                sent_timestamps.add(ts)
                count += 1
                print(f"Sent ({count}/{max_records}): {record}")
            else:
                print(f"Skipped duplicate timestamp: {ts}")

        time.sleep(poll_interval)

    producer.flush()
    producer.close()
    print(f"Producer stopped after sending {count} unique records.")

if __name__ == "__main__":
    main(max_records=100, poll_interval=10)
