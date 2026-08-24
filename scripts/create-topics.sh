#!/bin/bash

set -e

CONTAINER="kafka-zero-to-hero-kafka-1"

BOOTSTRAP_SERVER="localhost:9092"

TOPIC="devops-topic"


echo "Creating Kafka topic: $TOPIC"


MSYS_NO_PATHCONV=1 docker exec \
"$CONTAINER" \
/opt/kafka/bin/kafka-topics.sh \
--bootstrap-server "$BOOTSTRAP_SERVER" \
--create \
--if-not-exists \
--topic "$TOPIC" \
--partitions 3 \
--replication-factor 1


echo ""

echo "Available topics:"


MSYS_NO_PATHCONV=1 docker exec \
"$CONTAINER" \
/opt/kafka/bin/kafka-topics.sh \
--bootstrap-server "$BOOTSTRAP_SERVER" \
--list