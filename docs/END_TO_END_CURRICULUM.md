# End-to-End Enterprise Data Engineering Curriculum

> **Purpose:** The master syllabus for building one enterprise-style Retail & E-commerce Data Platform from source systems through ingestion, lake storage, warehouse, transformation, governance, operations, CI/CD and BI. Every lesson must be documented and implemented in this repository where practical.

## Learning agreement

- Study capacity: approximately **2 hours per day**.
- Learn in sequence, one lesson at a time. Pause whenever the learner asks a question; resume from the exact point of interruption.
- Teach the concept, business purpose, internal working, alternatives, trade-offs, project decision, hands-on implementation, validation, troubleshooting and interview scenarios.
- Every taught project concept must have a traceable GitHub record. Distinguish **Discussed**, **Implemented**, **Tested**, and **Deferred**. Never describe a discussion as an implementation.
- At the end of each learning day, update the relevant daily note and `PROJECT_LEARNING_JOURNAL.md`, inspect changes for secrets/generated files, commit and push through the appropriate branch/PR workflow, and verify the published result.
- Preserve existing work. Restarting the learning sequence does not mean deleting prior code, history or evidence.
- Free-only budget: use local/free tools and eligible trial credits cautiously. Never upgrade to paid usage, remove spending protections or provision a potentially billable cloud resource without explaining costs and obtaining explicit approval.
- Do not begin a time-limited Snowflake trial until the Snowflake phase is near.
- Build production-style engineering patterns in development environments. Do not misrepresent a free/trial lab as a real production deployment.

## Capstone project

**Enterprise Retail & E-commerce Data Platform**

Business domains: customers, products, orders, order details, payments, inventory, warehouses, delivery events, product catalogue APIs, customer reviews and invoices.

Target flow:

`SQL Server / CSV / REST APIs / JSON / PDF-TXT`
→ `Azure Data Factory`
→ `Azure Data Lake Storage Gen2` (landing, raw, processed, curated, archive)
→ `Snowflake` (RAW, STAGING, CORE, MARTS, DOCUMENTS, AUDIT)
→ `dbt Core + dbt-snowflake`
→ `Power BI`

Cross-cutting capabilities: Python utilities, Git/GitHub, CI/CD, identity and access, secrets management, data quality, metadata, lineage, audit, observability, alerting, retry/recovery, idempotency, performance, cost management and operational runbooks.

### Technology decisions

| Capability | Primary choice | Purpose |
|---|---|---|
| Operational source | SQL Server Developer (learning only) | Relational retail source |
| File/API source | Synthetic CSV/JSON and public/test APIs | Batch and semi-structured ingestion |
| Orchestration/ingestion | Azure Data Factory | Copy, orchestration, scheduling and monitoring |
| Data lake | ADLS Gen2 | Durable source-file and lake-zone storage |
| Warehouse | Snowflake | Central analytical warehouse |
| Transformation | Snowflake SQL and dbt | Standardization, business logic and marts |
| Programming | Python | API ingestion, document extraction and specialized utilities |
| Version control | Git/GitHub | Source, reviews and learning journal |
| CI/CD | GitHub Actions; ADF/Snowflake/dbt deployment workflows | Automated checks and controlled releases |
| BI | Power BI Desktop | Semantic models and business reporting |

Use additional technologies such as Kafka, Spark, Databricks, Delta Lake or AI services only when a concrete use case justifies them. Do not add tools for their own sake.

## Teaching and evidence standard

For each topic, record:
1. Definition and business problem.
2. Why the capability is needed.
3. Architecture and how it works.
4. Alternatives and comparison criteria.
5. Selected project approach and trade-offs.
6. Hands-on implementation and repository paths.
7. Normal-path and negative-path tests.
8. Operational concerns: security, cost, performance, monitoring and recovery.
9. Troubleshooting notes.
10. Basic, intermediate, advanced and scenario-based interview questions.
11. Assessment, gaps and exact next action.

Status labels:
- **Discussed:** explained, not built.
- **Implemented:** built in the project.
- **Tested:** execution evidence exists.
- **Deferred:** intentionally postponed, with reason.

## 20-phase curriculum and subtopics

### Phase 1 — Data engineering foundations and architecture
- Data engineering role, responsibilities and lifecycle.
- Data generation, ingestion, storage, processing, transformation, serving and governance.
- OLTP vs OLAP; operational systems vs analytical systems.
- Structured, semi-structured and unstructured data.
- ETL vs ELT; batch, micro-batch and streaming.
- Data warehouse vs data lake vs lakehouse.
- Medallion architecture and bronze/silver/gold concepts.
- On-premises, cloud and hybrid architecture.
- Requirements, SLAs/SLOs, data consumers and project lifecycle.
- Capstone requirements, source inventory, architecture diagrams and data-flow design.

**Deliverables:** business requirements, glossary, source inventory, context/container/flow diagrams and initial architecture decisions.

### Phase 2 — SQL Server and relational database engineering
- SQL Server editions and local database setup; SSMS.
- Database, schema, table, rows, columns and data types.
- Primary/foreign keys, unique/check/default constraints and relationships.
- Normalization (1NF–3NF), denormalization and referential integrity.
- SELECT, filtering, sorting, NULLs, CASE and built-in functions.
- Joins, set operators, grouping, aggregation and HAVING.
- Subqueries, CTEs, views, temporary tables and table variables.
- Window functions: ROW_NUMBER, RANK, DENSE_RANK, LAG, LEAD and running totals.
- DML/DDL, MERGE, transactions, isolation, error handling and stored procedures.
- Indexes, execution plans, statistics, SARGability, blocking and deadlocks.
- Source-system design, audit columns, created/updated timestamps and change tracking.

**Deliverables:** retail source database and documented schema with synthetic data.

### Phase 3 — Python for data engineering
- Types, collections, control flow, functions, modules and packages.
- Exceptions, context managers and reusable components.
- File handling: CSV, JSON, TXT and Excel.
- Pandas DataFrames, filtering, joins, nulls and transformations.
- HTTP/REST: methods, status codes, headers, auth, pagination, rate limits.
- SQL Server and Snowflake connectivity.
- Configuration, environment variables and secrets hygiene.
- Structured logging, run IDs, correlation IDs and exception propagation.
- Unit tests, fixtures, mocking and dependency management.
- API ingestion and document-processing utilities.

**Deliverables:** reusable API/file/database utilities and automated tests. Python supports the platform; it is not a substitute for learning the main data services.

### Phase 4 — Git, GitHub and software engineering
- Git working tree, staging, commits, remotes, fetch, pull and push.
- Branches, merges, rebases and conflict resolution.
- Feature branches, pull requests, reviews and approvals.
- Repository structure, README, Markdown documentation and ADRs.
- .gitignore, secret prevention and artifact hygiene.
- Issues, tasks, acceptance criteria and Definition of Done.
- Branch protection and release tagging.
- CI/CD concepts and GitHub Actions foundations.

**Deliverables:** consistent repository standards and review workflow.

### Phase 5 — Azure cloud fundamentals
- Cloud service models and deployment models.
- Regions, availability zones and resource hierarchy.
- Tenant, subscription, resource group and resources.
- Azure Portal, CLI and ARM concepts.
- Microsoft Entra ID, users, groups, service principals and managed identities.
- Azure RBAC, scopes and least privilege.
- Networking: VNet, subnet, DNS, firewall, public/private endpoints.
- Pricing calculator, budgets, alerts, quotas, free offers and cleanup.
- Secure configuration and environment separation.

**Deliverables:** cost-controlled Azure learning environment and access design, subject to explicit provisioning approval.

### Phase 6 — ADLS Gen2 and data lake design
- Storage accounts, containers, hierarchical namespace and Blob fundamentals.
- Landing, raw, standardized/processed, curated and archive zones.
- Folder naming, partitioning and file sizing.
- CSV, JSON, Parquet, Avro and ORC.
- Compression and serialization concepts.
- Access tiers, lifecycle, retention and archival.
- RBAC, ACLs, managed identity and storage security.
- Schema evolution, immutable raw retention and replay strategy.
- Data lake cost and performance.

**Deliverables:** retail lake layout, zone conventions, access model and representative files.

### Phase 7 — Azure Data Factory core
- ADF architecture, author/monitor/manage experiences.
- Pipelines, activities, datasets, linked services, source and sink.
- Azure Integration Runtime, Self-hosted IR and Managed VNet IR.
- Copy Activity and connector configuration.
- Lookup, Get Metadata, ForEach, If, Switch, Set Variable, Execute Pipeline, Web and Stored Procedure activities.
- Parameters, variables, dynamic content and expressions.
- Dependencies, success/failure/completion paths, retries and timeouts.
- Authentication, secure inputs/outputs and credential handling.
- Local SQL Server connectivity through Self-hosted IR.

**Deliverables:** real SQL Server-to-ADLS copy pipeline and monitored execution.

### Phase 8 — ADF advanced ingestion and orchestration
- Initial/full load and incremental load.
- Watermarks, high-watermarks and low-watermarks.
- SQL Server Change Tracking and CDC; capability and trade-off comparison.
- Insert/update/delete capture and late-arriving changes.
- Metadata/control tables and metadata-driven pipelines.
- Dynamic table lists, parameterized datasets and reusable child pipelines.
- Parallelism, concurrency, sequential processing and dependency control.
- Schedule, tumbling-window and event triggers.
- REST ingestion, pagination, authentication and throttling.
- Retry, timeout, quarantine, restart, backfill and reprocessing.
- Idempotency, duplicate prevention and reconciliation.
- ADF monitoring, alerts, diagnostics, performance and cost.

**Deliverables:** reusable ingestion framework with full and incremental patterns.

### Phase 9 — Snowflake foundations and architecture
- Cloud warehouse concepts and Snowflake architecture layers.
- Databases, schemas, tables, views and stages.
- Virtual warehouses, sizing, auto-suspend and auto-resume.
- Roles, users, grants and role hierarchy.
- Permanent, transient and temporary tables.
- Micro-partitions, metadata and pruning.
- Query Profile and warehouse monitoring.
- Time Travel, Fail-safe, cloning and data sharing concepts.
- Resource monitors, credit consumption and cost controls.
- Environment/schema strategy and object naming.

**Deliverables:** RETAIL_DW with RAW, STAGING, CORE, MARTS, DOCUMENTS and AUDIT schemas.

### Phase 10 — Snowflake ingestion
- Internal vs external stages.
- Named stages, storage integrations and credentials.
- File formats and CSV/JSON/Parquet loading.
- PUT/GET and COPY INTO.
- COPY options, validation, error handling and load history.
- Metadata columns and file-level audit.
- Snowpipe and auto-ingest architecture.
- ADF-to-Snowflake integration options.
- Bulk loading vs continuous ingestion.
- Duplicate/replay handling and load reconciliation.

**Deliverables:** ADLS-to-Snowflake RAW ingestion with load evidence.

### Phase 11 — Advanced Snowflake engineering
- MERGE, upserts and delete processing.
- Streams, Tasks, task graphs and scheduling.
- Dynamic Tables and refresh behavior.
- Streams vs Tasks vs Dynamic Tables trade-offs.
- VARIANT, OBJECT, ARRAY, JSON parsing and FLATTEN.
- Semi-structured schema evolution.
- Stored procedures, UDFs and Snowpark Python.
- SCD Type 1 and Type 2.
- Transactions, idempotency, audit and recovery.
- Query Profile, pruning, clustering, caching and warehouse tuning.

**Deliverables:** incremental change processing, JSON transformations and history management.

### Phase 12 — Data warehousing and dimensional modelling
- Requirements, business process, grain and dimensional design.
- Star vs snowflake schema.
- Fact tables: transaction, periodic snapshot and accumulating snapshot.
- Dimensions, surrogate/natural keys and conformed dimensions.
- Role-playing, junk, degenerate and bridge dimensions.
- SCD Types 0/1/2 and late-arriving facts/dimensions.
- Data marts, aggregates and semantic consistency.
- Retail sales, customer, product, payment and inventory models.

**Deliverables:** documented dimensional model and analytical fact/dimension design.

### Phase 13 — dbt Core and analytics engineering
- dbt architecture, installation, project and profiles.
- Sources, refs, models and DAG.
- View, table, incremental and ephemeral materializations.
- Seeds, snapshots and source freshness.
- Generic and singular tests; custom tests.
- Jinja, macros, variables, hooks and packages.
- Incremental strategies, unique keys and full refresh.
- Documentation, lineage and exposures.
- Environments, targets, selectors and commands.
- dbt parse/compile/run/test/build/docs.
- CI validation and deployment patterns.

**Deliverables:** tested, documented staging/core/mart dbt project.

### Phase 14 — Data quality, governance and metadata
- Accuracy, completeness, validity, consistency, uniqueness and timeliness.
- Profiling, validation, business rules and referential integrity.
- Schema drift/evolution and data contracts.
- Duplicate detection, reconciliation and quarantine.
- Source-to-target counts and financial control totals.
- Metadata, catalog, lineage and ownership.
- PII discovery, classification, masking and retention.
- Audit records, access reviews and governance workflows.

**Deliverables:** reusable data-quality rules, audit model and reconciliation evidence.

### Phase 15 — Semi-structured and unstructured data
- Nested JSON and XML.
- API event payloads and schema evolution.
- PDF/TXT/CSV/Excel and document metadata.
- Invoice and review ingestion use cases.
- OCR and text extraction concepts.
- Images and binary file handling.
- Schema-on-read and metadata extraction.
- Original-file retention in ADLS.
- Extracted text/metadata storage in Snowflake.
- Quarantine, failure handling and reprocessing.

**Deliverables:** document ingestion flow preserving original files and extracted metadata.

### Phase 16 — Power BI and analytical consumption
- Power BI Desktop and Service architecture.
- Snowflake connector and authentication.
- Import vs DirectQuery.
- Power Query and transformation boundaries.
- Semantic models, relationships and star schema.
- DAX measures, calculated columns and filter/row context.
- CALCULATE and time intelligence.
- Refresh, incremental refresh concepts and gateways.
- RLS, report design, KPI and dashboard usability.
- Performance Analyzer and model optimization.
- Publishing/licensing considerations.

**Deliverables:** sales, product, customer and inventory reports.

### Phase 17 — End-to-end orchestration and integration
- ADF, ADLS, Snowflake, dbt and Power BI dependency chain.
- Parameter propagation and environment configuration.
- Pipeline control/audit tables and run correlation.
- Scheduling and dependency management.
- Full/incremental orchestration.
- Reconciliation across source, lake, warehouse and marts.
- Failure recovery, restart, replay and backfill.
- End-to-end integration and regression tests.

**Deliverables:** repeatable end-to-end retail data workflow.

### Phase 18 — Security, reliability and production operations
- Least privilege and separation of duties.
- Managed identities, service principals and Key Vault.
- Snowflake RBAC, masking and row/column controls.
- Encryption at rest/in transit and network boundaries.
- Monitoring, logs, metrics, traces and alerting.
- Azure Monitor and Log Analytics concepts.
- SLAs/SLOs, incident severity and on-call runbooks.
- Root-cause analysis, recovery objectives and disaster recovery.
- Backup, retention, cost monitoring and capacity planning.
- Operational readiness and support handover.

**Deliverables:** security model, operational dashboard/alerts where available, runbooks and incident exercises.

### Phase 19 — CI/CD, infrastructure and release management
- DEV, TEST/UAT and PROD environment principles.
- Git feature/release/hotfix branching and pull requests.
- GitHub Actions workflows and automated quality gates.
- Python, SQL and dbt automated tests.
- ADF Git integration and deployment templates.
- Snowflake DDL and migration deployment.
- Environment-specific configuration and secrets.
- Infrastructure as Code fundamentals (ARM/Bicep where justified).
- Artifact/version promotion, approvals and rollback.
- Post-deployment smoke tests and release evidence.

**Deliverables:** controlled deployment workflow and documented release procedure.

### Phase 20 — Advanced architecture and interview readiness
- CDC architectures and event-driven systems.
- Batch vs streaming and Kafka fundamentals.
- Spark/distributed processing and lakehouse concepts.
- Delta Lake, medallion, data mesh and data fabric concepts.
- Scalability, partitioning, skew and distributed systems.
- Architecture trade-offs and capacity/cost estimation.
- SQL, Python, ADF, ADLS, Snowflake and dbt interview scenarios.
- Production incident troubleshooting and system design.
- Capstone walkthrough and technical documentation review.

**Deliverables:** architecture presentation, interview question bank, scenario answers and final project walkthrough.

## Future extension — AI-powered data platform (after core project)

This is a separate extension after the data engineering platform is implemented, tested and documented. Candidate capabilities:
- Natural-language questions over governed business metrics.
- Retrieval-augmented generation (RAG) over approved invoices, policies and documentation.
- Semantic search over document metadata and extracted text.
- AI-assisted data quality anomaly explanation and incident summarization.
- Metadata/lineage-aware data discovery assistant.
- Governed access, PII controls, evaluation datasets, prompt/version management, cost/latency monitoring and human approval.

Potential technologies will be selected later based on requirements, security, available free/approved budget and platform compatibility. AI must use governed, permission-aware data access; it must not bypass warehouse security. We will not provision AI services until separately planned and approved.

## Suggested pacing

The 20 phases are a curriculum sequence, not a promise that every topic fits into exactly 120 calendar days. At two hours/day, plan approximately 240 core learning hours and adjust based on implementation and assessments. Advanced and optional topics may extend the schedule.

## Daily session template

For each session, create/update `daily-learning/Day-XX-<topic>.md` with:
- Date and time spent.
- Learning objectives.
- Concepts and subtopics covered.
- Architecture and alternatives compared.
- Project decision and reason.
- Implementation steps and exact repository paths.
- Commands/configuration/code added.
- Tests and actual results.
- Errors and troubleshooting.
- Interview questions and answers practised.
- Knowledge check and gaps.
- Git commit/PR and verification links.
- Exact next action.

## Definition of Done for a learning day

A day is complete only when:
1. The planned concept has been taught and understood sufficiently.
2. The planned hands-on task is implemented or explicitly recorded as deferred with a reason.
3. Validation has been run and actual results recorded.
4. Daily notes and the master journal are updated.
5. Changes are reviewed for secrets, logs, local data and generated artifacts.
6. Changes are committed and pushed through the agreed branch/PR workflow.
7. The published GitHub files/commit are verified.
8. The next session's first action is recorded.

## Current restart status

- Learning sequence: **Restart at Phase 1, Lesson 1**.
- Existing repository implementation and history: **preserve; do not delete**.
- Prior Python foundation and customer CSV ETL: **historical foundation; not a reason to skip the new sequence**.
- Current lesson: **not started**.
- Next lesson: **What data engineering is, the data engineering lifecycle, and how our retail business scenario creates and consumes data**.
