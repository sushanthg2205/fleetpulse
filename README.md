\# Fleet Pulse - Real-Time Vehicle Telemetry Analytics Platform



\## Project Overview



Fleet Pulse is a real-time vehicle telemetry analytics platform built using Apache Kafka and Python.



The system simulates IoT vehicle telemetry data and detects:



\- Overspeeding

\- Low Fuel Levels

\- High Temperature Events



\## Architecture



Producer -> Kafka -> Consumer -> Real-Time Alerts



\## Technologies



\- Python

\- Apache Kafka

\- Docker

\- Zookeeper



\## Features



\- Real-time telemetry streaming

\- Kafka topics

\- Event-driven processing

\- Anomaly detection

\- Live alert generation



\## Project Structure



fleet-pulse/

│

├── src/

│ ├── producer.py

│ └── consumer.py

│

├── screenshots/

│ ├── kafka\_running.png

│ ├── producer\_output.png

│ └── consumer\_output.png

│

├── docker-compose.yml

└── README.md



\## Running



```bash

docker compose up -d

python producer.py

python consumer.py

