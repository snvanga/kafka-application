import json
import os

from kafka import KafkaConsumer


KAFKA_BOOTSTRAP_SERVERS = os.getenv(
    "KAFKA_BOOTSTRAP_SERVERS",
    "kafka:9092"
)


KAFKA_TOPIC = os.getenv(
    "KAFKA_TOPIC",
    "devops-topic"
)


consumer = KafkaConsumer(

    KAFKA_TOPIC,

    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,

    auto_offset_reset="earliest",

    enable_auto_commit=True,

    group_id="devops-consumer-group",

    value_deserializer=lambda value:
        json.loads(value.decode("utf-8"))

)


print("======================================")
print("Kafka Consumer Started")
print(f"Listening to topic: {KAFKA_TOPIC}")
print("======================================")


for message in consumer:

    print("")

    print("Topic:", message.topic)

    print("Partition:", message.partition)

    print("Offset:", message.offset)

    print("Message:", message.value)

    print("--------------------------------------")