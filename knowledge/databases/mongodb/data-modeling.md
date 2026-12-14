---
type: "Explanation"
title: "MongoDB data modeling"
description: "Use this page to choose MongoDB document shapes that match application access patterns."
tags: [databases, mongodb, data-modeling]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: mongodb-embedding
    title: MongoDB embedded data guidance
    resource: https://www.mongodb.com/docs/manual/data-modeling/embedding/
  - id: mongodb-referencing
    title: MongoDB document reference guidance
    resource: https://www.mongodb.com/docs/manual/data-modeling/referencing/
  - id: mongodb-schema-validation
    title: MongoDB schema validation
    resource: https://www.mongodb.com/docs/manual/core/schema-validation/
---

# MongoDB data modeling

## Purpose

Use this page to choose MongoDB document shapes that match application access patterns.

## Modeling decisions

| Situation | Prefer | Reason |
| --- | --- | --- |
| Related data is bounded and usually read together | Embed it in the parent document. | One database operation can retrieve the parent and embedded data.[^mongodb-embedding] |
| Related data grows without a clear bound | Store it in separate documents that reference the parent. | The parent stays within the 16 MiB BSON document limit as related records accumulate.[^mongodb-embedding][^mongodb-referencing] |
| Applications query related data independently or frequently change shared values | Consider references. | Keep one authoritative copy and query the related collection directly.[^mongodb-referencing] |
| Application code expects specific fields or types | Use schema validation. | The collection can check document shape on inserts and updates.[^mongodb-schema-validation] |
| Analytics spans many entities | Aggregation or analytical store. | Application documents are not always the best reporting model. |

## Access-pattern first workflow

1. List the screens, APIs, and jobs that read the data.
2. List update frequency and ownership for each part of the data.
3. Embed bounded one-to-one or one-to-few data that is read together.
4. Reference unbounded, independently updated, or independently secured data.
5. Add indexes for the most important query filters and sort patterns.

## Worked example

An order detail page reads its checkout address with the order. Embedding a
bounded address snapshot lets the application fetch both together. The
customer profile can still hold the current address for future orders.
For order history, keep the captured address as part of the order so a
profile edit does not alter what the order records.[^mongodb-embedding]

If the same order receives a long stream of independently queried tracking
events, store events as separate documents with an `orderId` reference.
Page through the event collection when the reader opens the timeline.
Decide which fields validation should require in both collections and
check each model against the actual order and timeline queries.[^mongodb-referencing][^mongodb-schema-validation]

## Common mistakes

- Embedding unbounded arrays that grow forever.
- Referencing everything because it feels relational.
- Adding indexes without checking whether they match real query shapes.
- Treating schema validation as unnecessary because MongoDB is flexible.

## Related links

- [MongoDB fundamentals](fundamentals.md)
- [MongoDB operations](operations.md)
- [Schema validation and indexing](schema-validation-and-indexing.md)
- [MongoDB data modeling documentation](https://www.mongodb.com/docs/manual/data-modeling/)
- [Back to MongoDB index](index.md)
- [Back to databases index](../index.md)
- [Back to root index](../../../README.md)

[^mongodb-embedding]: [MongoDB embedded data guidance](https://www.mongodb.com/docs/manual/data-modeling/embedding/)
[^mongodb-referencing]: [MongoDB document reference guidance](https://www.mongodb.com/docs/manual/data-modeling/referencing/)
[^mongodb-schema-validation]: [MongoDB schema validation](https://www.mongodb.com/docs/manual/core/schema-validation/)
