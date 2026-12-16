---
type: "Explanation"
title: "DocumentDB vs. MongoDB Atlas"
description: "Use this page to compare Amazon DocumentDB and MongoDB Atlas for MongoDB-oriented workloads on AWS."
tags: [cloud, aws, databases]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: documentdb-retryable-writes
    title: AWS retryable writes in Amazon DocumentDB
    resource: https://docs.aws.amazon.com/documentdb/latest/devguide/retryable-writes.html
  - id: mongodb-retryable-writes
    title: MongoDB retryable writes
    resource: https://www.mongodb.com/docs/manual/core/retryable-writes/
---

# DocumentDB vs. MongoDB Atlas

## Purpose

Use this page to compare Amazon DocumentDB and MongoDB Atlas for MongoDB-oriented workloads on AWS.

## Comparison

| Area | Amazon DocumentDB | MongoDB Atlas |
| --- | --- | --- |
| Provider | AWS managed service. | MongoDB managed service running on cloud infrastructure. |
| Compatibility | MongoDB-compatible API with service-specific limits and differences. | Native MongoDB service with MongoDB-managed feature support. |
| Operations | Integrated with AWS networking, IAM-adjacent controls, CloudWatch, and AWS billing. | MongoDB operational tooling, backups, upgrades, and cross-cloud options. |
| Migration risk | Requires compatibility testing for features, drivers, indexes, and queries. | Requires network, cost, and organization integration decisions. |

## Decision rule

Choose after testing the actual workload. Compatibility claims are not a substitute for running representative queries, transactions, aggregations, indexes, and failover scenarios.

## Check retryable writes before migrating

MongoDB drivers compatible with MongoDB 4.2 and later enable retryable
writes by default. For Amazon DocumentDB, check the exact engine version
and query planner before reusing the same client configuration. AWS
documents support from engine version 8.0.2 and excludes clusters using
query planner version 1.0. Earlier engine versions require
`retryWrites=false`.[^mongodb-retryable-writes][^documentdb-retryable-writes]

In a disposable target, use the application's actual driver version and
connection settings. Exercise a representative `updateOne` during a
controlled failover and verify the resulting document state. Test the
application's recovery separately for `updateMany`, which is outside the
retryable-write operation set. A passing test for one write shape gives
evidence for that operation and driver configuration.[^mongodb-retryable-writes][^documentdb-retryable-writes]

## Related links

- [MongoDB on AWS](mongodb-on-aws.md)
- [MongoDB operations](../../../databases/mongodb/operations.md)
- [Amazon DocumentDB documentation](https://docs.aws.amazon.com/documentdb/)
- [MongoDB Atlas documentation](https://www.mongodb.com/docs/atlas/)
- [Back to AWS databases](index.md)
- [Back to AWS index](../index.md)
- [Back to root index](../../../../README.md)

[^documentdb-retryable-writes]: [AWS retryable writes in Amazon DocumentDB](https://docs.aws.amazon.com/documentdb/latest/devguide/retryable-writes.html)
[^mongodb-retryable-writes]: [MongoDB retryable writes](https://www.mongodb.com/docs/manual/core/retryable-writes/)
