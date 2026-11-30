---
type: "Explanation"
title: "Relational vs. document databases"
description: "Use this page to decide whether a relational database or document database is a better starting point for a workload."
tags: [databases]
status: draft
audience: "Engineering learners and practitioners"
maintainer: "unassigned"
sources:
  - id: postgres-constraints
    resource: https://www.postgresql.org/docs/18/ddl-constraints.html
    title: PostgreSQL 18 constraints
  - id: mongo-modeling
    resource: https://www.mongodb.com/docs/manual/data-modeling/best-practices/
    title: MongoDB data modeling best practices
---

# Relational vs. document databases

## Purpose

Use this page to decide whether a relational database or document database is a better starting point for a workload.

## Decision guide

| Situation | Prefer | Reason |
| --- | --- | --- |
| Strong relational integrity and joins dominate | Relational database | Constraints and joins are first-class design tools. |
| Data is aggregate-shaped and read together | Document database | Documents can match application object boundaries. |
| Reporting requires many cross-entity queries | Relational or analytical model | Normalized data and SQL are often easier to query. |
| Schema evolves quickly but still has patterns | Document database with validation | Flexible documents support iteration with guardrails. |
| Transactions span many independent entities | Relational database | Multi-row consistency is often simpler to model. |

## Compare two ways to model orders

Suppose the app reads each order with its line items, keeps the price agreed
at purchase, and looks up the customer's current contact details separately.

| Design choice | Relational example | Document example |
| --- | --- | --- |
| Order with line items | Use order and line-item tables. The line item points to an order through a foreign key. | Embed a bounded list of line items in the order document. |
| Historical price | Store the purchase price on each line item. | Store the purchase price inside each embedded line item. |
| Current customer details | Keep details in a customer row and join through the customer key. | Keep details in a customer document and reference its ID. |

Embedding lets MongoDB read the order and its embedded items together.
PostgreSQL foreign keys let the database enforce the relationship between
separate rows. If you reference a customer from a MongoDB order, decide how
your application will check that the customer exists and what happens when
the customer is deleted.[^mongo-modeling][^postgres-constraints]

Test the design against three operations before choosing it: read a complete
order, change the customer's contact details, and try to save an order
pointing to an absent customer. The first two reveal how much data each
operation touches. The third shows where the relationship is enforced.

## Practical rule

Choose the data model that makes the most important reads and writes simple, explicit, and safe. Do not choose a database only because it is familiar, fashionable, or managed by the current cloud provider.

## Related links

- [Verify SQLite foreign key enforcement](sqlite-foreign-keys.md)
- [MongoDB fundamentals](mongodb/fundamentals.md)
- [MongoDB data modeling](mongodb/data-modeling.md)
- [Back to databases index](index.md)
- [Back to root index](../../README.md)

[^postgres-constraints]: [PostgreSQL 18 constraints](https://www.postgresql.org/docs/18/ddl-constraints.html)
[^mongo-modeling]: [MongoDB data modeling best practices](https://www.mongodb.com/docs/manual/data-modeling/best-practices/)
