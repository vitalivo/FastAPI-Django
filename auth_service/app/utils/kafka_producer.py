from confluent_kafka import Producer
import os
import json
from datetime import datetime

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "kafka:9092")
KAFKA_TOPIC = os.getenv("KAFKA_TOPIC", "user_registered")

producer = Producer({'bootstrap.servers': KAFKA_BOOTSTRAP_SERVERS})

def publish_user_registered_event(user_id: str, email: str):
    event = {
        "user_id": user_id,
        "email": email,
        "timestamp": str(datetime.utcnow())
    }
    producer.produce(KAFKA_TOPIC, json.dumps(event))
    producer.flush()