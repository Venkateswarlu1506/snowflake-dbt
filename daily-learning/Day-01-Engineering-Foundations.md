# Day 1 — Data Engineering Foundations, SDLC, Agile, Git and Environments

**Project:** Enterprise Retail & E-commerce Data Platform  
**Repository:** [Venkateswarlu1506/snowflake-dbt](https://github.com/Venkateswarlu1506/snowflake-dbt)  
**Learning format:** Concept → comparison → project application → interview practice  
**Status:** Concepts introduced; local setup and implementation are still pending.

---

## 1. Learning objectives

By the end of this session, the learner should be able to:

- Explain the data engineering lifecycle.
- Explain the Software Development Lifecycle (SDLC).
- Distinguish the data engineering lifecycle from SDLC.
- Understand Agile delivery terminology.
- Distinguish Git branches from deployment environments.
- Explain why feature branches and pull requests are used.
- Explain how the same tested release is promoted through DEV, UAT and PROD.
- Identify likely causes when a pipeline works in DEV but fails in UAT.

## 2. Project business scenario

We are building an enterprise retail and e-commerce data platform. The business has data spread across multiple systems:

| Source | Example data |
|---|---|
| SQL Server | Customers, orders, products, payments |
| CSV files | Inventory and operational extracts |
| REST APIs | Product information and delivery events |
| PDFs and text files | Invoices, reviews and supporting documents |

Business users need reliable, governed data for sales, customer, inventory and product reporting.

### Target data flow

1. Source systems generate business data.
2. Azure Data Factory (ADF) ingests and orchestrates data movement.
3. Azure Data Lake Storage Gen2 (ADLS Gen2) stores landing and raw files.
4. Snowflake stores and processes warehouse data in RAW, STAGING and CORE layers.
5. dbt builds analytics models in MARTS.
6. Power BI presents business reports and dashboards.

Cross-cutting engineering capabilities include security, audit, data quality, monitoring, retries, recovery, cost management and performance.

## 3. Data engineering lifecycle

The data engineering lifecycle describes how data moves from generation to business consumption.

| Stage | Meaning | Project example |
|---|---|---|
| Generate | Data is created by operational systems | New orders and customer records |
| Ingest | Data is collected from sources | ADF and Python ingestion |
| Store | Data is persisted | ADLS and Snowflake |
| Transform | Data is cleaned, standardised and modelled | Snowflake SQL and dbt |
| Serve | Trusted data is made available | Snowflake MARTS |
| Consume | Users and applications use the data | Power BI dashboards |
| Govern | Data is protected, monitored and controlled | RBAC, audit, quality and lineage |

**Key point:** The data engineering lifecycle is about the journey of data, not the process the engineering team follows to build software.

## 4. Software Development Lifecycle (SDLC)

SDLC describes how a team plans, builds, tests, releases and maintains software.

Typical stages:

1. Requirements — understand the business need.
2. Design — define architecture and technical decisions.
3. Development — write Python, SQL, dbt and pipeline code.
4. Testing — validate correctness, reliability and edge cases.
5. Review — inspect code changes before merging.
6. Deployment — release approved code into target environments.
7. Monitoring — observe health, performance and failures.
8. Maintenance — fix defects and improve the platform.

### Data engineering lifecycle vs SDLC

- Data engineering lifecycle: how data is generated, ingested, stored, transformed, served and consumed.
- SDLC: how the team builds, tests, deploys and maintains the software that processes that data.

Both are required. A pipeline can have a correct data flow but still be poorly engineered if it has no testing, controlled deployment, monitoring or recovery process.

## 5. Agile delivery

Agile organises work into small increments so that teams can deliver and validate capabilities progressively.

Common terms:

- **Epic:** A large capability, such as customer data ingestion.
- **User story:** A small business requirement, such as loading customer records incrementally.
- **Task:** A specific implementation activity.
- **Sprint:** A time-boxed development period, commonly one or two weeks.
- **Acceptance criteria:** Conditions that must be satisfied for a story to be accepted.
- **Definition of Done:** The team's agreed minimum quality standard for completed work.

### Example user story

As a data engineer, I want to load customer records from SQL Server into ADLS so that downstream systems can process customer data.

Acceptance criteria:

- The pipeline loads the expected customer records.
- The pipeline records its execution status.
- Failed runs can be retried safely.
- Duplicate delivery does not create duplicate records.
- Source and target record counts can be reconciled.

## 6. Git branches vs deployment environments

These concepts are related but are not interchangeable.

**Git branch:** A separate line of source-code development and version history.

**Deployment environment:** An isolated place containing deployed code, runtime configuration and infrastructure resources.

| Git branch | Deployment environment |
|---|---|
| Controls code history and collaboration | Hosts deployed code and resources |
| Examples: main, develop, feature branches | Examples: DEV, UAT, PROD |
| Used for development and release management | Used for testing and running deployed workloads |

A branch is not itself a server or runtime environment.

## 7. Planned Git branching strategy

We will use a simplified GitFlow approach appropriate for learning and scalable to a team.

| Branch | Purpose |
|---|---|
| `main` | Production-approved code |
| `develop` | Integration branch; changes intended for DEV |
| `feature/<ticket>-<short-name>` | Short-lived feature development branches created from develop |
| `release/<version>` | Release stabilisation and UAT |
| `hotfix/<ticket>-<short-name>` | Urgent production fixes created from main |

### Normal development flow

1. Create a feature branch from `develop`.
2. Implement the change.
3. Run local checks and tests.
4. Push the feature branch to GitHub.
5. Open a Pull Request (PR) into `develop`.
6. Review the change and pass automated checks.
7. Merge the PR.
8. Deploy the integration version to DEV.
9. Create a release branch for UAT stabilisation.
10. After UAT approval, promote the exact tested release to PROD and record it in `main`.

A hotfix starts from `main`; after the urgent production correction, merge it back into `develop) and any active release branches as appropriate so the fix is not lost.

### Why not develop directly on main?

- Protect production-approved code.
- Isolate incomplete work.
- Enable parallel development.
- Run automated checks before integration.
- Support peer review and traceability.
- Reduce the risk of accidental production changes.

## 8. DEV, UAT and PROD environments

| Environment | Purpose | Typical data |
|---|---|---|
| DEV | Development and engineering testing | Synthetic development data |
| UAT | Business acceptance testing | Masked or approved test data |
| PROD | Live business operations | Governed production data |

### Branch-to-environment mapping

| Branch/release | Typical deployment destination |
|---|---|
| Feature branch | Local development; optional temporary test deployment |
| `develop` | DEV |
| `release/<version>` | UAT |
| Approved release / `main` | PROD |
| Hotfix | Controlled emergency production deployment |

This is our planned workflow. It has not yet been implemented in the repository.

### Artifact promotion

Promote the exact same tested commit or build artifact through DEV, UAT and PROD. Do not manually rewrite code for each environment.

Environment-specific settings—such as storage locations, database names, endpoints and credentials—must be supplied through controlled configuration and secret management.

This approach reduces discrepancies and makes the deployed version traceable.

## 9. Troubleshooting: works in DEV, fails in UAT

A useful investigation sequence:

1. **Verify release identity:** Did UAT receive the exact intended commit/build that passed in DEV?
2. **Compare configuration:** Are UAT endpoints, database names, storage paths and parameters correct?
3. **Check secrets and permissions:** Can the UAT identity access the required resources?
4. **Compare source data and schema:** Is UAT receiving different data, nulls, formats or schema versions?
5. **Check dependencies:** Are package versions, linked services, drivers and runtime versions consistent?
6. **Inspect execution details:** Read the pipeline run logs, error messages, parameters and timestamps.
7. **Reproduce safely:** Use approved test data and avoid changing production or UAT data without authorisation.

Do not assume that the environment itself is the root cause. Use evidence from logs and configuration comparisons to isolate the failure.

## 10. Production-grade engineering controls

We will implement these controls incrementally throughout the project.

### Code quality
- Python formatting, linting and unit tests.
- dbt parsing, compilation and data tests.
- SQL and YAML/JSON validation.
- Dependency and secret scanning.

### Data quality
- Duplicate detection.
- Null and uniqueness checks.
- Source-to-target reconciliation.
- Schema-change detection.
- Incremental-load and restart testing.
- Freshness and volume checks.

### Operational readiness
- Logs and audit records.
- Retry and recovery procedures.
- Alerts and ownership.
- Deployment records and rollback plans.
- Access control and secret management.

## 11. Learner assessment

| Question | Learner response | Feedback |
|---|---|---|
| Difference between data engineering lifecycle and SDLC | Data engineering is how data moves based on business requirements; SDLC is how the team builds, tests, deploys and maintains. | Correct. Refine by naming the data lifecycle stages and SDLC stages. |
| Difference between branch and environment | Branch is where code is developed and maintained; deployment is code deployed into DEV, UAT and PROD. | Mostly correct. A branch is a line of source-code development/version history, not a runtime environment. |
| Why feature branches instead of direct changes to main? | Main is final code deployed to environments; if something goes wrong it causes problems, so develop in branches and merge later. | Correct. Also mention isolation, parallel work, review and automated checks. |
| Why promote the same tested release? | To avoid code discrepancies. | Correct. The professional concept is promoting the exact same tested commit/build artifact. |
| DEV succeeds but UAT fails: what first? | UAT. | Incomplete. First verify the release identity, then investigate configuration, permissions/secrets, data/schema, dependencies, parameters and logs. |

## 12. Key takeaways

- Data engineering lifecycle and SDLC solve different problems; both are essential.
- Git branches manage source-code collaboration and version history.
- DEV, UAT and PROD are deployment environments, not Git branches.
- Feature branches and PRs protect stable code and provide review and testing gates.
- Promote the same tested release through environments.
- Diagnose deployment failures using release identity, configuration, permissions, data, dependencies and logs.

## 13. Next session — Day 2

Prepare the local Windows 11 development workstation:

1. Check/install Git and configure identity.
2. Clone the GitHub repository.
3. Check Python installation and create a virtual environment.
4. Establish the initial professional project folder structure.
5. Understand `.gitignore`, README, dependency files and configuration.
6. Create the first feature branch and practise the Git workflow.

No paid Azure or Snowflake resources are required for this local setup.

---

**Session status:** Day 1 concepts covered and learner assessment reviewed.  
**Implementation status:** No branches, cloud resources or CI/CD workflows created yet.
