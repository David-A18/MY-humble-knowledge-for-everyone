---
type: How-to Guide
title: Read a SQLite query plan before and after an index
description: Check how a composite index changes a filtered and sorted query in SQLite.
tags: [databases, sqlite, indexes]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
  - id: query-plan
    resource: https://www.sqlite.org/eqp.html
    title: SQLite EXPLAIN QUERY PLAN
  - id: planner
    resource: https://www.sqlite.org/queryplanner.html
    title: SQLite query planner
---

# Read a SQLite query plan before and after an index

Use `EXPLAIN QUERY PLAN` to see how SQLite accesses rows and whether it
needs a separate sort. Compare a query before and after an index while keeping
its filter, sort, and data fixed.[^query-plan]

## Run a local comparison

This Python example creates a private in-memory database. It compares the
same query with and without an index on customer and timestamp.

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as db:
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, created_at INTEGER)")
    db.executemany(
        "INSERT INTO orders VALUES (?, ?, ?)",
        ((i, i % 100, i) for i in range(1, 1001)),
    )
    query = "SELECT id FROM orders WHERE customer_id = ? ORDER BY created_at DESC LIMIT 3"

    for label in ("Before index", "After index"):
        if label == "After index":
            db.execute("CREATE INDEX orders_customer_recent ON orders(customer_id, created_at DESC)")
        print(label)
        for row in db.execute("EXPLAIN QUERY PLAN " + query, (42,)):
            print(row[3])
        print(db.execute(query, (42,)).fetchall())
```

On SQLite 3.50.4, the first plan showed a table scan and a temporary B-tree
for sorting. The second used `orders_customer_recent` as a covering index,
and neither the results nor their order changed. The leading index column
supports the customer filter, and the next column provides timestamp order
within that customer.[^query-plan][^planner]

## Interpret the result

Treat plan output as a diagnostic for people. Its format can change between
SQLite releases. For a production decision, inspect a plan with representative
data and measure read and write costs under the expected workload.[^query-plan][^planner]

## Related links

- [Databases](index.md)
- [SQLite foreign key enforcement](sqlite-foreign-keys.md)
- [Knowledge home](../index.md)

[^query-plan]: [SQLite EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html)
[^planner]: [SQLite query planner](https://www.sqlite.org/queryplanner.html)
