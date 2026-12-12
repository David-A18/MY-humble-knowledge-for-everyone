"""Lab-only producer, offset observer and read-only SQLite inspector."""
import argparse
import json
import os
from pathlib import Path
import sqlite3
import sys
from kafka import KafkaConsumer, KafkaProducer, TopicPartition
from kafka.errors import KafkaTimeoutError, NoBrokersAvailable


def snapshot():
    uri = Path("/state/aggregate.sqlite").as_uri() + "?mode=ro"
    with sqlite3.connect(uri, uri=True) as db:
        db.execute("BEGIN")
        watermark = db.execute("SELECT max_ts-30 FROM progress WHERE id=1").fetchone()[0]
        return {"watermark": watermark,
                "totals": [dict(region=r, window_start=s, count=n, amount_cents=c,
                                finalized=s+60 <= watermark)
                           for r, s, n, c in db.execute("SELECT region,start,count,cents FROM totals ORDER BY start,region")],
                "late_count": db.execute("SELECT count(*) FROM late").fetchone()[0],
                "seen_ids": [r[0] for r in db.execute("SELECT id FROM seen ORDER BY id")]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("produce", "unavailable", "offsets", "snapshot"))
    args = parser.parse_args()
    servers = os.environ["BOOTSTRAP_SERVERS"]
    if args.mode == "snapshot":
        print(json.dumps(snapshot()))
    elif args.mode == "offsets":
        consumer = KafkaConsumer(bootstrap_servers=servers, group_id="kb-aggregate-v1",
                                 enable_auto_commit=False, request_timeout_ms=15000)
        try:
            partition = TopicPartition("orders", 0)
            print(json.dumps({"committed": consumer.committed(partition, timeout_ms=10000),
                              "end": consumer.end_offsets([partition])[partition],
                              "partitions": sorted(consumer.partitions_for_topic("orders") or [])}))
        finally:
            consumer.close()
    else:
        producer = None
        try:
            producer = KafkaProducer(bootstrap_servers=servers, acks="all", retries=0,
                                     api_version=(3, 9), max_block_ms=4000,
                                     request_timeout_ms=4000)
            offsets = []
            for line in sys.stdin:
                if line.strip():
                    result = producer.send("orders", line.strip().encode(), partition=0).get(timeout=8)
                    offsets.append(result.offset)
            if args.mode == "unavailable":
                raise RuntimeError("Producer unexpectedly reached the stopped broker")
            print(json.dumps({"offsets": offsets}))
        except (KafkaTimeoutError, NoBrokersAvailable) as error:
            if args.mode != "unavailable":
                raise
            print(json.dumps({"failed_as_expected": True, "error_type": type(error).__name__}))
        finally:
            if producer:
                producer.close(timeout=1)


if __name__ == "__main__":
    main()
