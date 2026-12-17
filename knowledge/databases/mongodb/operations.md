---
type: "Explanation"
title: "MongoDB operations"
description: "Use this page to operate MongoDB with attention to query performance, replication, sharding, backup, and recovery."
tags: [databases, mongodb, operations]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: mongodb-mongodump
    title: MongoDB mongodump reference
    resource: https://www.mongodb.com/docs/database-tools/mongodump/
  - id: mongodb-restore-examples
    title: MongoDB consistent dump and restore examples
    resource: https://www.mongodb.com/docs/database-tools/mongorestore/mongorestore-examples/
  - id: mongodb-sharded-dump
    title: MongoDB sharded cluster dump procedure
    resource: https://www.mongodb.com/docs/manual/tutorial/backup-sharded-cluster-with-database-dumps/
---

# MongoDB operations

## Purpose

Use this page to operate MongoDB with attention to query performance, replication, sharding, backup, and recovery.

## Operational checks

| Area | Check | Why it matters |
| --- | --- | --- |
| Indexes | Query plans and index usage. | Missing or unused indexes create slow reads and high CPU. |
| Replication | Replica lag and primary health. | Lag affects failover and read freshness. |
| Sharding | Chunk distribution and shard key quality. | Poor distribution creates hot shards. |
| Backup | Recovery point and restore tests. | Backups only matter when restores work. |
| Security | Authentication, authorization, TLS, and audit needs. | Databases often hold sensitive business data. |

## Performance investigation sequence

1. Identify the slow operation and collection.
2. Check the filter, sort, projection, and index coverage.
3. Review document size and result cardinality.
4. Check whether writes, locks, or replication lag are contributing.
5. Confirm whether the workload belongs in MongoDB or in an analytical system.

## Verify a logical backup

For a full dump from a replica-set member, `mongodump --oplog` captures the
writes that occur during the dump in `oplog.bson`. Restore with
`mongorestore --oplogReplay` to apply those entries. This procedure requires a
full replica-set member dump, so it cannot be combined with a database or
collection filter. The captured oplog ends with the dump window. Check the
target server version or feature compatibility version against the Database
Tools documentation before planning the restore.[^mongodb-mongodump][^mongodb-restore-examples]

For a self-managed sharded cluster, use MongoDB's coordinated procedure.
Its logical dump method requires stopping the balancer, writes, and
schema transformations during the backup.[^mongodb-sharded-dump]

For a restore drill, use a disposable target and record the backup window,
restore duration, and expected application queries. Verify representative
documents and index definitions, then compare the recovered state and
elapsed time against the team's recovery targets. Include writes from the
dump window in the sample when testing oplog replay.[^mongodb-restore-examples]

## Related links

- [MongoDB fundamentals](fundamentals.md)
- [MongoDB data modeling](data-modeling.md)
- [Replication, sharding, and consistency](replication-sharding-and-consistency.md)
- [MongoDB operations documentation](https://www.mongodb.com/docs/manual/administration/)
- [Back to MongoDB index](index.md)
- [Back to databases index](../index.md)
- [Back to root index](../../../README.md)

[^mongodb-mongodump]: [MongoDB mongodump reference](https://www.mongodb.com/docs/database-tools/mongodump/)
[^mongodb-restore-examples]: [MongoDB consistent dump and restore examples](https://www.mongodb.com/docs/database-tools/mongorestore/mongorestore-examples/)
[^mongodb-sharded-dump]: [MongoDB sharded cluster dump procedure](https://www.mongodb.com/docs/manual/tutorial/backup-sharded-cluster-with-database-dumps/)
