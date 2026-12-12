import json
import os
import sys
import time
from kafka import KafkaConsumer
from kafka import TopicPartition
from kafka.errors import CommitFailedError, KafkaError
from kafka.structs import OffsetAndMetadata
from aggregate import Aggregator

def consume(consumer, state):
    for message in consumer:
        outcome = state.apply(json.loads(message.value))
        # Commit only the processed position: committing all fetched positions can lose work.
        consumer.commit({TopicPartition(message.topic, message.partition):
                         OffsetAndMetadata(message.offset + 1, "", -1)})
        print(json.dumps({"outcome": outcome, **state.snapshot()}), flush=True)


def consume_with_recovery(create_consumer, state, pause=time.sleep):
    """Rejoin after retriable client failures; replay committed positions into saved state."""
    while True:
        consumer = None
        try:
            consumer = create_consumer()
            consume(consumer, state)
            return
        except KafkaError as error:
            if not (error.retriable or isinstance(error, CommitFailedError)):
                raise
            print("Recreating Kafka client after " + type(error).__name__, file=sys.stderr, flush=True)
        finally:
            if consumer is not None:
                consumer.close(autocommit=False, timeout_ms=5000)
        pause(1)


def create_consumer():
    return KafkaConsumer("orders", bootstrap_servers=os.environ["BOOTSTRAP_SERVERS"],
                         group_id="kb-aggregate-v1", enable_auto_commit=False,
                         auto_offset_reset="earliest")


if __name__ == "__main__":
    state = Aggregator("/state/aggregate.sqlite")
    try:
        consume_with_recovery(create_consumer, state)
    finally:
        state.close()
