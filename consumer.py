from kafka import KafkaConsumer
import json

consumer = KafkaConsumer(
    'vehicle_telemetry',
    bootstrap_servers='localhost:9092',
    auto_offset_reset='earliest',
    value_deserializer=lambda x: json.loads(x.decode('utf-8'))
)

print("🚀 Consumer started... Listening for anomalies...\n")

for message in consumer:
    data = message.value

    vehicle_id = data['vehicle_id']
    speed = data['speed']
    fuel = data['fuel']
    temperature = data['temperature']

    # 🚨 Anomaly Detection
    if speed > 100:
        print(f"🚨 Overspeed Alert! Vehicle {vehicle_id} going at {speed} km/h")

    if fuel < 20:
        print(f"⛽ Low Fuel Alert! Vehicle {vehicle_id} fuel at {fuel}%")

    if temperature > 100:
        print(f"🌡️ High Temperature Alert! Vehicle {vehicle_id} temp at {temperature}°C")