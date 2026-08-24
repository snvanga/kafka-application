import json
import os

from flask import Flask, request, jsonify
from kafka import KafkaProducer


app = Flask(__name__)


KAFKA_BOOTSTRAP_SERVERS = os.getenv(
    "KAFKA_BOOTSTRAP_SERVERS",
    "kafka:9092"
)


KAFKA_TOPIC = os.getenv(
    "KAFKA_TOPIC",
    "devops-topic"
)


producer = KafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)


@app.route("/health")
def health():

    return jsonify({
        "status": "healthy"
    })


@app.route("/events", methods=["POST"])
def create_event():

    data = request.get_json()

    if not data:

        return jsonify({
            "error": "Request body is required"
        }), 400


    producer.send(
        KAFKA_TOPIC,
        data
    )

    producer.flush()


    return jsonify({

        "status": "success",

        "message": "Event sent to Kafka",

        "topic": KAFKA_TOPIC,

        "data": data

    }), 201


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=8000
    )