"""Lab-only abrupt exit after SQLite commit and before Kafka offset commit."""
import os
from kafka import KafkaConsumer
from aggregate import Aggregator
from consume import consume


class CrashAfterState(Aggregator):
    def apply(self, event):
        outcome = super().apply(event)
        if event["id"] == "crash":
            print("LAB: SQLite committed crash event; exiting before offset commit", flush=True)
            os._exit(73)
        return outcome


if __name__ == "__main__":
    consumer = KafkaConsumer("orders", bootstrap_servers=os.environ["BOOTSTRAP_SERVERS"],
                             group_id="kb-aggregate-v1", enable_auto_commit=False,
                             auto_offset_reset="earliest")
    consume(consumer, CrashAfterState("/state/aggregate.sqlite"))
