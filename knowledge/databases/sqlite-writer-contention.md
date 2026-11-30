---
type: How-to Guide
title: Reproduce SQLite writer contention locally
description: Observe SQLITE_BUSY on a second connection and verify that rollback releases the writer.
tags: [databases, sqlite, transactions]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
  - id: transactions
    resource: https://www.sqlite.org/lang_transaction.html
    title: SQLite transaction control
  - id: python-sqlite
    resource: https://docs.python.org/3/library/sqlite3.html
    title: Python sqlite3 reference
---

# Reproduce SQLite writer contention locally

SQLite permits one write transaction at a time. Use `BEGIN IMMEDIATE` to
request a write transaction up front. It can return `SQLITE_BUSY` if another
connection already has a write transaction.[^transactions]

## Run two connections against one file

Run the example with Python 3.12 or later. Both connections open the same
temporary database file. The second uses a zero-second busy timeout so the
contention is immediately visible.[^python-sqlite]

```python
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as tmp:
    path = Path(tmp) / "orders.db"
    with (
        closing(sqlite3.connect(path, autocommit=True)) as first,
        closing(sqlite3.connect(path, autocommit=True, timeout=0)) as second,
    ):
        first.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY)")
        first.execute("BEGIN IMMEDIATE")
        first.execute("INSERT INTO orders VALUES (1)")
        try:
            second.execute("BEGIN IMMEDIATE")
        except sqlite3.OperationalError as error:
            assert error.sqlite_errorcode == sqlite3.SQLITE_BUSY
            print("Second writer is busy")
        else:
            raise AssertionError("Expected writer contention")
        first.execute("ROLLBACK")

        second.execute("BEGIN IMMEDIATE")
        second.execute("INSERT INTO orders VALUES (2)")
        second.execute("COMMIT")
        assert first.execute("SELECT id FROM orders").fetchall() == [(2,)]
        print("Second writer committed after rollback")
```

On SQLite 3.50.4, the second connection reported `SQLITE_BUSY` while the
first held the write transaction. After rollback, it committed successfully.
The final query confirmed that only the second connection's row persisted.

## Apply the result

Keep write transactions short. If you retry a failed `BEGIN IMMEDIATE`,
bound the wait and retry count. A busy error at `COMMIT` needs separate
handling because the transaction can remain active. Check the failing
operation before choosing what to retry.[^transactions][^python-sqlite]

## Related links

- [Databases](index.md)
- [SQLite foreign key enforcement](sqlite-foreign-keys.md)
- [SQLite query plans](sqlite-query-plans.md)
- [Knowledge home](../index.md)

[^transactions]: [SQLite transaction control](https://www.sqlite.org/lang_transaction.html)
[^python-sqlite]: [Python sqlite3 reference](https://docs.python.org/3/library/sqlite3.html)
