from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

while True:
    data = {
        "vehicle_id": random.randint(1, 5),
        "speed": random.randint(40, 120),
        "fuel": random.randint(10, 100),
        "temperature": random.randint(20, 120)
    }

    print("Sending:", data)
    producer.send('vehicle_telemetry', data)
    time.sleep(2)