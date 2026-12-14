# Day 01 — Data Engineering and the Data Lifecycle

> **Status:** In progress — restart sequence, Phase 1, Lesson 1. This document is the durable learning note for the lesson. Update it with the learner's answers, implementation evidence and final status before closing the learning day.

## Learning objectives

By the end of this lesson, the learner should be able to:
- Define data engineering in business terms.
- Explain the data engineering lifecycle.
- Distinguish the data engineering lifecycle from SDLC.
- Trace one retail business event from its source to a business report.
- Identify the responsibilities of the data engineer at each lifecycle stage.

## 1. What is data engineering?

**Data engineering is the discipline of designing, building and operating systems that reliably collect, move, store, transform and deliver data so that people and applications can use it.**

A data engineer does not merely write SQL or copy files. The engineer builds and operates the dependable data paths that turn source-system records into trustworthy, usable information.

Examples:
- Capture new orders from an operational database.
- Transfer source data into cloud storage.
- Load and transform it in a warehouse.
- Validate that order totals reconcile with the source.
- Make trusted sales metrics available to analysts and business users.
- Monitor failures and recover without silently losing or duplicating data.

## 2. Why businesses need data engineering

A retail business may store customer details in one system, orders in another, payments in a payment provider, inventory in warehouse software and delivery events in a carrier API. Each system has its own structure, timing and reliability.

Without a managed data platform:
- Teams manually combine spreadsheets.
- Metrics can disagree between departments.
- Updates and late-arriving records may be missed.
- Failed loads can leave incomplete reports.
- Sensitive data may be copied without proper controls.
- Business users cannot easily trace a metric back to its source.

A data platform provides controlled ingestion, storage, transformation, quality checks, governance and delivery.

## 3. The data engineering lifecycle

The lifecycle is the end-to-end journey of data and the engineering capabilities needed to manage it.

1. **Generate/source:** Operational applications, databases, APIs, files, devices and external providers create data.
2. **Ingest:** Batch or streaming processes bring data into the platform.
3. **Store:** Data is retained in appropriate systems such as a data lake or warehouse.
4. **Process/transform:** Data is parsed, standardized, validated, joined and modelled.
5. **Serve:** Curated datasets and governed interfaces are made available.
6. **Consume:** BI reports, analytics, applications and data science use the data.
7. **Govern and operate across every stage:** Security, privacy, metadata, lineage, quality, monitoring, cost, reliability and recovery are continuous responsibilities.

The lifecycle is not always a one-way line. Data can be replayed, reprocessed, corrected or backfilled. Monitoring and quality checks can send data back for investigation.

## 4. Retail example: one order from source to report

Suppose a customer places an order for two products.

| Lifecycle stage | What happens in our project | Example technology |
|---|---|---|
| Generate | The retail application writes an order and order lines | SQL Server |
| Ingest | New or changed records are extracted | Azure Data Factory |
| Store | Original extracts are retained by date/table in the lake | ADLS Gen2 |
| Process | Data is loaded, standardized, validated and deduplicated | Snowflake SQL |
| Model | Orders, customers and products are shaped into facts and dimensions | dbt |
| Serve | Curated sales metrics are exposed to reporting | Snowflake MARTS |
| Consume | Business users view sales and product performance | Power BI |
| Govern/operate | Runs are audited, access is controlled, failures alert operators | ADF monitoring, Snowflake controls, GitHub and operational tooling |

This is our intended architecture, not a claim that these cloud services have already been provisioned or connected.

## 5. Data engineering lifecycle vs SDLC

These are related but different concepts.

| Data engineering lifecycle | Software development lifecycle (SDLC) |
|---|---|
| Describes how data moves from creation to trusted use | Describes how software is planned, built, tested, released and maintained |
| Focuses on ingestion, storage, transformation, quality, serving and governance | Focuses on requirements, design, coding, testing, review, deployment and maintenance |
| Example: ingest yesterday's orders and produce a trusted sales fact table | Example: develop, test, review and release the pipeline code that performs that ingestion |

They work together. We use SDLC practices to build and operate the software that implements the data engineering lifecycle.

## 6. Continuous engineering responsibilities

These are not optional final steps. They apply throughout the lifecycle:
- **Reliability:** retries, recovery, replay and idempotency.
- **Data quality:** completeness, validity, uniqueness, consistency and reconciliation.
- **Security:** identity, least privilege, encryption and secrets management.
- **Observability:** logs, metrics, traces, alerts and run identifiers.
- **Governance:** ownership, metadata, lineage, classification and retention.
- **Performance and cost:** right-sized compute, partitioning, efficient queries and resource cleanup.

## 7. Project implementation status

- **Discussed in this lesson:** data engineering definition, lifecycle stages, retail order example, lifecycle vs SDLC.
- **Implemented:** not yet for this lesson.
- **Tested:** not applicable yet.
- **Deferred:** detailed architecture diagrams and tool-by-tool design are later lessons.
- **Next practical step:** map our retail source systems and business data domains before selecting detailed ingestion patterns.

## 8. Knowledge check

Answer in your own words; do not memorise the definitions.

1. What problem does a data engineer solve for a retail company?
2. Explain the data engineering lifecycle in order, using a customer order as your example.
3. What is the difference between the data engineering lifecycle and SDLC?
4. Why are data quality, security and monitoring continuous responsibilities rather than one-time steps?
5. If a dashboard shows incorrect sales, which lifecycle stages might need investigation, and why?

## Session closeout

- **Date:** 2026-12-14
- **Time spent:** To be recorded at session close.
- **Learner answers:** Pending.
- **Assessment:** Pending.
- **Implementation evidence:** No cloud services or project pipeline created in this lesson.
- **Git commit/PR:** To be recorded at day close.
- **Next exact action:** Review the learner's knowledge-check answers, clarify gaps, then continue to the retail business scenario and source-system inventory.
