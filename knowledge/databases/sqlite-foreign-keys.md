---
type: How-to Guide
title: Verify foreign key enforcement in SQLite
description: Check connection-level enforcement and test that an order requires an existing customer.
tags: [databases, sqlite, sql]
status: draft
audience: Engineering learners and practitioners
maintainer: unassigned
sources:
  - id: foreign-keys
    resource: https://www.sqlite.org/foreignkeys.html
    title: SQLite foreign key support
  - id: pragma-check
    resource: https://www.sqlite.org/pragma.html#pragma_foreign_key_check
    title: SQLite foreign_key_check pragma
  - id: python-sqlite
    resource: https://docs.python.org/3/library/sqlite3.html
    title: Python sqlite3 reference
---

# Verify foreign key enforcement in SQLite

An order can reference an existing customer through a foreign key. SQLite
enables enforcement per connection. Configure and verify it when opening
each connection, before starting a transaction. Changing the setting inside
a transaction has no effect.[^foreign-keys]

## Test an order constraint

Run this standalone example with Python 3.12 or later. It uses a private
in-memory database and enables autocommit so the pragma runs outside a
transaction.[^foreign-keys][^python-sqlite]

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:", autocommit=True)) as db:
    db.execute("PRAGMA foreign_keys = ON")
    assert db.execute("PRAGMA foreign_keys").fetchone() == (1,)
    db.executescript("""
        CREATE TABLE customers (id INTEGER PRIMARY KEY);
        CREATE TABLE orders (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL REFERENCES customers(id)
        );
        INSERT INTO customers VALUES (1);
        INSERT INTO orders VALUES (101, 1);
    """)

    try:
        db.execute("INSERT INTO orders VALUES (102, 9)")
    except sqlite3.IntegrityError as error:
        assert error.sqlite_errorcode == sqlite3.SQLITE_CONSTRAINT_FOREIGNKEY
        print("Orphan order rejected")
    else:
        raise AssertionError("The foreign key did not reject the order")

    assert db.execute("SELECT id FROM orders").fetchall() == [(101,)]
    assert db.execute("PRAGMA foreign_key_check").fetchall() == []
```

Expect `Orphan order rejected`. The script checks the specific error code,
confirms the valid order remains, and verifies that the database has no
foreign key violations. This example passed with SQLite 3.50.4 on
Windows.[^pragma-check][^python-sqlite]

## Check an existing database

Run `PRAGMA foreign_key_check;` to find violations already stored in the
database. Investigate any returned rows before treating the existing data
as consistent. Enabling enforcement and checking stored data are separate
steps.[^foreign-keys][^pragma-check]

## Related links

- [Databases](index.md)
- [Relational vs. document databases](relational-vs-document-databases.md)
- [Knowledge home](../index.md)

[^foreign-keys]: [SQLite foreign key support](https://www.sqlite.org/foreignkeys.html)
[^pragma-check]: [SQLite foreign_key_check pragma](https://www.sqlite.org/pragma.html#pragma_foreign_key_check)
[^python-sqlite]: [Python sqlite3 reference](https://docs.python.org/3/library/sqlite3.html)
