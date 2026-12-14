# Enterprise Retail Data Engineering Project — Learning & Build Journal

> **Purpose:** This is the master project journal for architecture, decisions and cumulative progress. Maintain one separate Markdown learning record per study day under `daily-learning/`, as requested, and update this master journal with key milestones. Do not create other standalone documentation unless agreed.

## 1. Project at a glance

- **Project:** Enterprise Retail & E-commerce Data Platform
- **Repository:** https://github.com/Venkateswarlu1506/snowflake-dbt
- **Primary goal:** Build an end-to-end, enterprise-style data platform while learning the concepts and preparing for technical interviews and relevant exams.
- **Study capacity:** Approximately 1–1.5 hours per day.
- **Planning horizon:** 120 days as an initial estimate; adjust based on demonstrated understanding and available time. This is not a guarantee of job or interview outcomes.

### Business scenario

Build a retail analytics platform that integrates:

- Structured data: customers, orders, products, payments and inventory from SQL Server and CSV files.
- Semi-structured data: REST API responses, order tracking events and nested JSON.
- Unstructured data: invoices, customer reviews, delivery documents and selected PDF/TXT/image files.

Keep original unstructured files in the data lake. Extract useful text and metadata where appropriate; do not force raw documents or images into relational tables.

## 2. Target architecture

**Source systems → Azure Data Factory (ADF) → Azure Data Lake Storage Gen2 (ADLS Gen2) landing/raw → Snowflake RAW → Snowflake STAGING/CORE → dbt MARTS → Power BI**

Cross-cutting requirements: security, access control, auditability, monitoring, data quality, retries, restartability, idempotency, lineage, performance and cost management.

### Technology choices (initial baseline)

| Area | Selected technology | Role |
|---|---|---|
| Source systems | SQL Server, CSV, REST APIs, PDF/TXT/images | Operational and external data |
| Ingestion/orchestration | Azure Data Factory | Primary ingestion and orchestration |
| Data lake | Azure Data Lake Storage Gen2 | Landing, raw, processed and archive storage |
| Cloud data platform | Snowflake | Central warehouse and data processing |
| Programming | Python | API ingestion, document extraction, validation and utilities |
| Snowflake processing | Snowflake SQL, COPY INTO, Snowpipe, Streams, Tasks, Dynamic Tables and Snowpark Python | Loading and selected platform-native processing |
| Analytics transformation | dbt Core + dbt-snowflake | Governed staging/core/mart transformations |
| Version control | GitHub | Source control, documentation and collaboration |
| CI/CD | GitHub Actions | Automated checks and deployment workflow |
| Reporting | Power BI | Business dashboards |

**Design principle:** ADF is the primary orchestrator; dbt owns analytics transformation; Snowflake-native features are used where they add clear value. Avoid implementing the same transformation logic in multiple tools.

### Snowflake database and schema plan

Database: `RETAIL_DW`

- `RAW` — raw/bronze ingested data.
- `STAGING` — standardized and lightly cleaned/silver data.
- `CORE` — reusable business entities and integrated silver data.
- `MARTS` — business-ready gold facts, dimensions and aggregates managed by dbt.
- `DOCUMENTS` — extracted document text and metadata.
- `AUDIT` — pipeline runs, load statistics, reconciliation and operational records.

Original document files remain in ADLS; Snowflake stores extracted content and metadata when useful.

## 3. How every lesson will be taught

For each topic, cover the following, as relevant:

1. What it is and why it exists.
2. How it works internally and in a real pipeline.
3. Alternatives and their trade-offs.
4. When each alternative is appropriate.
5. Which option this project uses and why.
6. Architecture and end-to-end data flow.
7. Hands-on implementation in this repository.
8. Validation: normal loads, inserts, updates, deletes, duplicates, schema changes, failures and restart/recovery.
9. Troubleshooting and operational considerations.
10. Interview questions: basic, intermediate, advanced and scenario-based, with answers and reasoning.
11. Update this journal with the concept, decision, commands/code references, test evidence and open questions.
12. Short assessment and revision.

Label each topic as:
- **Implemented:** built and tested in this project.
- **Comparison / study:** learned and compared, but not implemented unless needed.
- **Interview / exam priority:** important knowledge even if not used directly in the project.

Do not treat interview preparation as memorizing definitions. Explain the reasoning behind design choices.

## 4. Daily study routine

### Standard 60-minute session
- 20 minutes: concept and comparison.
- 25 minutes: hands-on implementation.
- 10 minutes: interview questions and scenarios.
- 5 minutes: revision and journal update.

### Optional 90-minute session
Use the additional time for deeper implementation, test cases, troubleshooting or scenario questions.

At the end of each session, record what was completed and the exact next action. If a concept is not understood, revisit it before moving forward.

## 5. Initial 120-day roadmap

The schedule is a guide, not a deadline. Adjust pace according to practical results.

| Phase | Days | Focus | Expected deliverable |
|---|---:|---|---|
| 1 | 1–10 | Data engineering fundamentals, architecture, Azure/ADLS/Snowflake overview, Git and local setup | Working learning environment and architecture understanding |
| 2 | 11–25 | SQL and Python foundations for data engineering | SQL practice and reusable Python utilities |
| 3 | 26–45 | ADF and ADLS: ingestion, orchestration, incremental loads, security and monitoring | Source-to-ADLS pipelines |
| 4 | 46–60 | Snowflake foundations, stages, file formats, COPY, Snowpipe and semi-structured data | RAW/bronze ingestion |
| 5 | 61–70 | Advanced Snowflake: Streams, Tasks, Dynamic Tables, Snowpark, SCD, audit and recovery | Incremental processing and operational controls |
| 6 | 71–85 | dbt, dimensional modelling, tests, snapshots, macros and documentation | Staging, core and mart models |
| 7 | 86–95 | Unstructured data, data quality, Git workflows and CI/CD | Document processing and automated checks |
| 8 | 96–105 | End-to-end integration, Power BI, reconciliation, monitoring, security and optimization | Integrated platform and dashboards |
| 9 | 106–120 | Interview/exam revision, troubleshooting and mock scenarios | Project walkthrough and readiness assessment |

### Phase 1 — fundamentals and setup (Days 1–10)
- Data engineering lifecycle and responsibilities.
- ETL vs ELT; batch vs streaming; structured vs semi-structured vs unstructured.
- Data lake, warehouse, lakehouse and medallion architecture.
- Azure fundamentals, ADLS Gen2, Snowflake architecture and Git/GitHub.
- Local development setup and environment safety.

### Phase 2 — SQL and Python (Days 11–25)
- SQL filtering, grouping, joins, subqueries, CTEs and set operators.
- Window functions: ROW_NUMBER, RANK, DENSE_RANK, LAG and LEAD.
- NULL handling, CASE, date/string functions, MERGE and deduplication.
- Keys, constraints, normalization, transactions, views and stored procedures.
- Query plans and optimization fundamentals.
- Python types, collections, functions, modules, file handling, CSV/JSON, APIs, exceptions, logging, Pandas, connectors and pytest.

### Phase 3 — ADF and ADLS (Days 26–45)
- ADF architecture, integration runtimes, linked services, datasets and Copy Activity.
- Lookup, ForEach, If Condition, Get Metadata, parameters, variables and dynamic content.
- Triggers, dependencies, retries, monitoring and error handling.
- Full vs incremental loads; watermark vs CDC vs SQL Server Change Tracking.
- Metadata-driven pipelines, REST pagination, Key Vault and managed identity.
- Azure IR vs self-hosted IR; schedule vs tumbling-window triggers; sequential vs parallel execution.
- ADLS containers, folder conventions, partitioning, file formats, ACLs, lifecycle and security.

### Phase 4 — Snowflake ingestion and architecture (Days 46–60)
- Databases, schemas, tables, virtual warehouses and access basics.
- Internal vs external stages; file formats; COPY INTO; Snowpipe.
- VARIANT, parsing and FLATTEN.
- Micro-partitions, pruning, clustering and query profile basics.
- Time Travel, cloning, table types, caching, resource monitors and warehouse sizing.
- COPY INTO vs Snowpipe; scale-up vs scale-out; clustering vs pruning.

### Phase 5 — advanced Snowflake (Days 61–70)
- MERGE, Streams, Tasks and task graphs.
- Dynamic Tables, procedures, UDFs and Snowpark Python.
- Transactions, SCD Type 1/Type 2, idempotency and deduplication.
- Audit, reconciliation, recovery, performance and cost.
- Streams vs Tasks; Tasks vs Dynamic Tables; SQL vs Snowpark; SCD1 vs SCD2.

### Phase 6 — dbt and data modelling (Days 71–85)
- Sources, refs, models, materializations and project configuration.
- Views, tables, incremental and ephemeral models.
- Snapshots, generic/singular tests, macros/Jinja, seeds and packages.
- Documentation, lineage, source freshness, environments and commands.
- Star vs snowflake schema, facts/dimensions, grain, surrogate keys and conformed dimensions.

### Phase 7 — unstructured data, quality and automation (Days 86–95)
- PDF/TXT extraction and document metadata; image/document processing options.
- Schema evolution, quarantine, validation and data quality.
- Git branches, commits, pull requests and code review.
- GitHub Actions, CI/CD, environment configuration and secrets.
- Logging, monitoring, alerts and lineage.

### Phase 8 — end-to-end integration (Days 96–105)
- Connect ingestion, lake, Snowflake and dbt workflows.
- Build Power BI sales, customer, inventory and product reporting.
- Scheduling, dependencies, audit, reconciliation and failure handling.
- Review security, cost and performance.

### Phase 9 — interview and exam preparation (Days 106–120)
- SQL/Python, ADF/ADLS, Snowflake and dbt revision.
- Architecture and design trade-offs.
- Scenario-based troubleshooting and production support.
- Mock interviews and a clear project walkthrough.
- For any certification-specific plan, verify the current official exam name and syllabus before relying on it.

## 6. Important comparison topics to retain

These comparisons must be explicitly taught, even if only one option is implemented:

- ETL vs ELT; batch vs streaming.
- Full/bulk vs incremental ingestion.
- Watermark vs CDC vs Change Tracking.
- Azure IR vs self-hosted IR.
- ADF schedule vs tumbling-window triggers.
- ADF Lookup vs Get Metadata; sequential vs parallel.
- ADLS folder partitioning and file formats.
- Snowflake COPY INTO vs Snowpipe; internal vs external stages.
- Snowflake table types; warehouse scale-up vs scale-out.
- Micro-partition pruning vs clustering.
- Streams vs Tasks; Tasks vs Dynamic Tables.
- SQL stored procedures vs Snowpark.
- SCD Type 1 vs Type 2.
- dbt view vs table vs incremental vs ephemeral materializations.
- Star schema vs snowflake schema.
- Git branching and deployment strategies.

For incremental ingestion, the intended project pattern is to perform an initial historical bulk load, then incremental loads where source capabilities allow. Start with a watermark approach for suitable entities, then study and implement CDC/Change Tracking where supported. Design for updates/deletes, duplicate delivery, failed runs, restartability and idempotency.

## 7. Progress tracker

Update this table after each study session. Do not mark a topic complete until its practical or assessment criteria have been met.

| Phase | Status | Evidence / notes |
|---|---|---|
| 1. Fundamentals and setup | Not started | |
| 2. SQL and Python | Not started | |
| 3. ADF and ADLS | Not started | |
| 4. Snowflake ingestion | Not started | |
| 5. Advanced Snowflake | Not started | |
| 6. dbt and modelling | Not started | |
| 7. Documents, quality and CI/CD | Not started | |
| 8. End-to-end integration | Not started | |
| 9. Interview and exam preparation | Not started | |

## 8. Session-by-session learning log

Append a new entry after every lesson. Keep prior entries; do not replace the history.

### Session 0 — project charter and learning approach
- **Status:** Project scope and learning method agreed.
- **Project:** Enterprise Retail & E-commerce Data Platform.
- **Repository:** `Venkateswarlu1506/snowflake-dbt`.
- **Working agreement:** Maintain this single master journal as the ongoing record.
- **Environment known so far:** Windows 11; GitHub available; Python available; Azure and Snowflake accounts not yet set up.
- **Daily time budget:** 1–1.5 hours maximum.
- **Next session:** Day 1 — data engineering lifecycle, what a data engineer does, and how the retail platform will use data from source to report.
- **Open setup items:** Confirm local Python/Git versions and plan Azure/Snowflake account setup when needed. Never put passwords, access tokens, private keys or other secrets in this file.

### Reusable session entry template

Copy this template at the end of the file after each session:

#### Day N — [topic]
- **Date:**
- **Time spent:**
- **Learning objectives:**
- **Concepts explained:**
- **How it works:**
- **Alternatives and comparison:**
- **Project decision and reason:**
- **Implementation completed:**
- **Files/code changed:**
- **Tests performed and results:**
- **Failures / troubleshooting:**
- **Interview questions practised:**
- **Assessment result / gaps:**
- **Status:** Not started / In progress / Completed
- **Next session — exact first action:**

## 9. Architecture decision record (ADR) log

Record material decisions here with context and trade-offs.

| ADR | Decision | Reason | Status |
|---|---|---|---|
| ADR-001 | Use ADF as primary ingestion/orchestration | Central orchestration for the Azure-based ingestion path | Accepted |
| ADR-002 | Use ADLS Gen2 for landing and raw file retention | Separates durable source data from warehouse transformations | Accepted |
| ADR-003 | Use Snowflake as the central analytical platform | Centralized cloud warehouse and processing | Accepted |
| ADR-004 | Use dbt for analytics transformations | Versioned, testable and documented transformation layer | Accepted |
| ADR-005 | Use Python for APIs, document processing and specialized validation | Flexible support for tasks not best expressed as SQL/ADF activities | Accepted |
| ADR-006 | Keep unstructured originals in ADLS and load extracted metadata/text as needed | Preserves source artifacts without forcing them into relational tables | Accepted |
| ADR-007 | Start with bulk historical load, then incremental ingestion where supported | Practical initial load and efficient ongoing processing | Accepted |

For each new ADR, add: context/problem, options considered, decision, consequences/trade-offs, implementation status and date.

## 10. Quality gates and readiness targets

Use these as learning targets, not guarantees:

- SQL: 80% on topic assessments.
- Python: 75%.
- ADF/ADLS: 80%.
- Snowflake: 80%.
- dbt: 75%.
- Data engineering fundamentals: 80%.
- Able to explain the complete architecture, data flow and design decisions.
- Able to troubleshoot realistic pipeline and data-quality scenarios.

## 11. Rules for maintaining this journal

1. This is the one master learning/build document.
2. Update it at the end of every session.
3. Record what was actually implemented separately from what was only discussed.
4. Include test evidence and unresolved issues; never claim an untested feature works.
5. Record alternatives and why the project selected one approach.
6. Keep commands and code snippets useful and reproducible; reference repository paths.
7. Never store secrets or personal credentials.
8. At the beginning of a new session, resume from the latest **Next session — exact first action** entry.


## 12. Enterprise software engineering and release-management model

This project will be engineered and operated like a professional software product, not as a set of disconnected tutorials. Every pipeline, SQL model, Python package, ADF asset, dbt model, test and deployment configuration must follow a controlled development lifecycle.

### 12.1 Git branching strategy

Use a simplified GitFlow-style strategy with protected long-lived branches:

| Branch | Purpose | Deployment / use |
|---|---|---|
| `main` | Production-approved code only | Production release source |
| `develop` | Integrated next-release code | DEV deployment |
| `feature/<ticket>-<short-name>` | One feature or change per branch | Local development and PR checks |
| `release/<version>` | Stabilization of a planned release | UAT deployment and business validation |
| `hotfix/<ticket>-<short-name>` | Urgent production correction | Fast-tracked validation and production release |

Typical flow:
1. Create a feature branch from `develop`.
2. Implement a small, focused change; run local checks and tests.
3. Push the branch and open a pull request into `develop`.
4. CI runs formatting, linting, unit tests, dbt checks and relevant static validation.
5. Review and approve the PR; merge to `develop`.
6. Deploy the integrated build to DEV and run integration/data-quality tests.
7. Cut a release branch from the tested `develop` commit.
8. Deploy that release candidate to UAT; run business acceptance, reconciliation and regression tests.
9. After approval, merge the release to `main`, tag the release and deploy the same artifact/commit to PROD.
10. Merge release fixes back into `develop`. For a production emergency, branch from `main`, validate the hotfix, release it, then merge it back into `develop`.

**Important:** Branches are code-management boundaries; DEV/UAT/PROD are runtime environments. Do not create permanent branches named `dev`, `uat` and `prod` merely to represent environments. That pattern can cause code drift. Use feature/release branches and deploy approved commits into isolated environments.

### 12.2 Pull request and repository controls

- Protect `main` and `develop`; prohibit direct pushes for normal work.
- Require pull requests, successful CI checks and at least one review where team size permits.
- Require resolved review conversations and up-to-date branches before merge.
- Use meaningful commit messages and link changes to work items/issues.
- Keep changes small and reversible.
- Add CODEOWNERS for critical areas when ownership is established.
- Use tags/releases to identify production versions.
- Never commit credentials, tokens, private keys, connection strings or real customer data.
- Use `.gitignore`, secret scanning and dependency/security scanning where available.

For this solo learning project, simulate the review gate with a PR and self-review; retain the same process so it can scale to a team.

### 12.3 Environment separation

Each environment must have its own configuration, identities, permissions, data boundaries and deployment target.

| Component | DEV | UAT | PROD |
|---|---|---|---|
| Azure | Development resource group/resources | UAT resource group/resources | Production resource group/resources |
| ADLS Gen2 | Dev storage/container paths | UAT storage/container paths | Prod storage/container paths |
| ADF | Dev factory or isolated dev workspace | UAT factory | Production factory |
| Snowflake | Dev database/roles/warehouse | UAT database/roles/warehouse | Prod database/roles/warehouse |
| dbt | Dev target/schema | UAT target/schema | Prod target/schema |
| Secrets | Dev Key Vault / identity | UAT Key Vault / identity | Prod Key Vault / identity |
| Power BI | Development workspace | UAT workspace | Production workspace |
| Data | Synthetic or masked development data | Representative masked/test data | Approved governed production data |

Use separate Azure resource groups and storage boundaries. For strongest production isolation, use separate Snowflake accounts per environment where budget and organizational controls allow. For a cost-conscious learning setup, separate databases, schemas, warehouses, roles and storage integrations can simulate isolation within one Snowflake account; document this as a learning compromise, not equivalent to account-level isolation.

Never allow DEV jobs or credentials to write to PROD. Use least-privilege service identities and separate secrets per environment.

### 12.4 Configuration and secrets

- Keep environment-specific values in configuration, not hard-coded in pipeline logic.
- Parameterize storage accounts/containers, Snowflake database/schema/warehouse, integration endpoints and runtime settings.
- Store secrets in Azure Key Vault or an approved secret manager.
- Use managed identities or workload identity federation/OIDC where supported; avoid long-lived credentials.
- GitHub Actions should use protected environments and scoped permissions. Require manual approval for production deployment.
- Do not put secrets in this journal, source files, logs, screenshots or commit history.

### 12.5 CI and CD responsibilities

**Continuous Integration (CI) on feature pull requests:**
- Python formatting/linting and unit tests.
- SQL/dbt parsing and compilation.
- dbt unit/generic tests where applicable.
- YAML/JSON and configuration validation.
- Secret/dependency/security checks.
- ADF template or asset validation where applicable.
- Build a versioned release artifact where the deployment design requires it.

**Continuous Delivery/Deployment (CD):**
- Deploy the approved commit/artifact to DEV automatically after merge.
- Promote a tested release candidate to UAT.
- Require UAT/business approval before PROD.
- Deploy the exact approved release to PROD; do not rebuild or manually edit source code between environments.
- Run post-deployment smoke tests and data reconciliation.
- Maintain rollback/recovery instructions and release history.

### 12.6 Data engineering-specific quality gates

A pipeline is not production-ready merely because it ran successfully. Add checks for:
- Source-to-target row counts and control totals.
- Schema drift and unexpected columns/types.
- Nulls, uniqueness, referential integrity and accepted values.
- Duplicate delivery and idempotent re-runs.
- Late-arriving and out-of-order data.
- Inserts, updates and deletes.
- Watermark correctness and CDC recovery.
- Partial failures, retries and restartability.
- Data freshness, SLA and volume anomalies.
- Access permissions, PII handling and audit history.

Use synthetic data in DEV. Use masked or approved test data in UAT. Production data access must be restricted and audited.

### 12.7 Platform-specific release notes

- **ADF:** Use a collaboration branch for development and the generated publish artifact/branch (commonly `adf_publish`) as part of the ADF deployment mechanism. Treat generated deployment output differently from hand-maintained application source; deploy parameterized templates through controlled pipelines. We will verify the exact ADF Git/publish workflow during the ADF phase.
- **dbt:** Use environment-specific profiles/targets and schemas; keep credentials out of `profiles.yml` in Git. Run parse/compile/tests in CI and deploy models to the matching Snowflake environment.
- **Snowflake:** Version DDL and migration scripts; deploy roles/grants and objects in a repeatable, reviewed order. Use least privilege and environment-specific variables.
- **Python:** Package dependencies, pin versions, test modules, and promote the same build through environments.
- **Power BI:** Separate workspaces and use controlled deployment/promotion with environment-specific connections.

### 12.8 Release and operations lifecycle

For each release, record:
- Release identifier, commit SHA and included changes.
- CI results and approvals.
- DEV integration test evidence.
- UAT business sign-off and reconciliation results.
- PROD deployment time and operator/automation identity.
- Smoke-test results, monitoring status and rollback plan.
- Incidents, defects and follow-up actions.

Production support includes alert triage, runbooks, incident severity, root-cause analysis, backfills, safe reprocessing, data correction approvals and post-incident actions.

### 12.9 Engineering standards we will implement progressively

- Consistent naming conventions and folder structure.
- Reusable, modular and parameterized pipelines.
- Idempotent ingestion and deterministic transformations.
- Automated tests at Python, SQL, dbt and pipeline levels.
- Structured logs, correlation/run IDs and audit tables.
- Data contracts and documented schemas.
- Peer review and traceable changes.
- Infrastructure/configuration as code where appropriate.
- Repeatable deployments and rollback/recovery procedures.
- Architecture decision records for material design choices.

### 12.10 Implementation status

- **Agreed target:** Professional DEV → UAT → PROD lifecycle with Git-based change control.
- **Branch model:** `main`, `develop`, feature branches, release branches and hotfix branches.
- **Not yet implemented:** Branch protection, environment resources, GitHub Actions workflows, deployment approvals, CI/CD and environment-specific configuration.
- **Next implementation point:** Establish local development standards and the Git branching workflow before building the first production-style pipeline. Environment resources will be provisioned progressively when the corresponding Azure/Snowflake setup lessons begin.


---

## Day 1 — Data engineering lifecycle, SDLC, Agile, Git and environments

### Learning objectives
- Distinguish the data engineering lifecycle from the software development lifecycle (SDLC).
- Explain the difference between Git branches and deployed environments.
- Understand why feature branches, pull requests and protected production code are used.
- Explain why the same tested release is promoted through DEV, UAT and PROD.
- Begin troubleshooting environment-specific deployment failures.

### Concepts covered
- Data engineering lifecycle: data generation, ingestion, storage, transformation, serving, consumption and governance.
- SDLC: requirements, design, development, testing, review, deployment, monitoring and maintenance.
- Agile delivery: epics, user stories, tasks, sprints, acceptance criteria and Definition of Done.
- Branches represent source-code development/version history; environments are isolated deployed infrastructure and runtime configuration.
- Planned simplified GitFlow: `main`, `develop`, short-lived `feature/*`, `release/*` and `hotfix/*`.
- Planned promotion: `develop` to DEV; release branch to UAT; approved, same tested release to PROD.
- Troubleshooting DEV-success/UAT-failure by checking release identity, configuration, secrets/permissions, source data/schema, dependencies, parameters and logs.

### Learner assessment and feedback
1. Data engineering lifecycle vs SDLC — correct understanding: data engineering describes how data moves to business use; SDLC describes how the team builds, tests, deploys and maintains software.
2. Git branch vs environment — mostly correct. Refinement: a branch is a line of source-code development/version history, not a runtime environment. An environment is where deployed code and its configuration/resources run.
3. Feature branches — correct. They isolate changes, protect production-approved code, enable parallel work, and support testing and review before merging.
4. Same release promotion — correct. The goal is to avoid discrepancies by promoting the exact tested commit/build artifact rather than manually changing code between environments.
5. DEV succeeds but UAT fails — answer needs more detail. First verify that UAT received the same intended release; then compare environment configuration, secrets and permissions, source data/schema, dependencies, parameters and execution logs to isolate the cause.

### Key decisions and implementation status
- Continue with the simplified GitFlow strategy already defined in this journal.
- Do not create permanent Git branches named `dev`, `uat` or `prod`; these are deployment environments, not branch names.
- Do not provision paid Azure or Snowflake resources during the initial local setup.
- Next: establish local Windows development standards, Git configuration, repository clone, Python virtual environment and project structure. Cloud environments will be introduced later with cost and security considerations.

### Revision questions
- Explain the difference between a data engineering lifecycle and SDLC.
- Explain branch versus environment using a concrete example.
- Describe the feature-branch-to-pull-request workflow.
- Explain artifact promotion across DEV, UAT and PROD.
- List the first checks when a deployment works in DEV but fails in UAT.


### Day 2 — Local development setup (in progress)

- **Workstation:** Windows 11; commands executed in PowerShell.
- **Git installation:** Installed Git for Windows from the official distribution. Verified `git version 2.56.1.windows.2` and executable path `C:\Program Files\Git\cmd\git.exe`.
- **Git author identity:** Configured and verified global `user.name=Venkateswarlu1506` and `user.email=157394764+Venkateswarlu1506@users.noreply.github.com`.
- **Privacy/security note:** The GitHub noreply address keeps the personal email out of commit metadata. Git author identity is commit attribution, not GitHub authentication.
- **Completed:** Git installation, PATH verification and global author identity configuration.
- **Pending:** Clone the repository, verify remotes/status, inspect Python installation, create a virtual environment, establish project structure and practise feature-branch workflow.
- **Daily detail:** `daily-learning/Day-02-Local-Development-Setup.md`.
- **Next exact action:** Clone `https://github.com/Venkateswarlu1506/snowflake-dbt.git` into the local source/repositories folder, then verify the working tree and remote.


#### Day 2 progress update — local repository cloned
- **Local path:** `C:\Users\gundl\source\repos\snowflake-dbt`.
- **Current branch:** `main` (`git branch --show-current`).
- **Working tree:** Clean; local branch reported up to date with `origin/main`.
- **Remote:** `origin` fetch and push URLs both point to `https://github.com/Venkateswarlu1506/snowflake-dbt.git`.
- **Result:** Local clone and remote configuration verified.
- **Next exact action:** Run `py --version`, `python --version` and `where.exe python` in the repository directory to inspect the installed Python interpreter before creating `.venv`.


#### Day 2 progress update — Python 3.12.10 installed

- **Initial diagnosis:** Common Python installation folders and Python-related PATH entries were not found; `py` was initially unavailable and `python` displayed the Microsoft Store execution-alias message.
- **Installation approach:** Configured the Windows Python Installation Manager and explicitly installed Python 3.12 with `py install 3.12`.
- **Installer verification:** The manager reported successful signature verification of the official Windows runtime index, then downloaded and extracted Python 3.12.10.
- **Verified runtime:** `py -3.12 --version` returned `Python 3.12.10`; `py list` reported Python 3.12.10, 64-bit, managed by PythonCore.
- **Outstanding command-resolution issue:** `where.exe python` returned `C:\Users\gundl\AppData\Local\Microsoft\WindowsApps\python.exe`, indicating the plain `python` command currently resolves to the WindowsApps alias. The version-specific `py -3.12` launcher works.
- **Next action:** Review Windows App execution aliases for `python.exe` and `python3.exe`, reopen PowerShell, and verify command resolution. Then create the repository virtual environment and confirm `.venv/` is ignored by Git.
- **Daily detail:** `daily-learning/Day-02-Local-Development-Setup.md`.


#### Day 2 progress update — Python command resolution verified

- **Runtime:** Python 3.12.10 is installed and available through the Python Installation Manager.
- **Verified:** `py --version` and `py -3.12 --version` both return Python 3.12.10.
- **Verified launcher path:** `where.exe py` returns `C:\Users\gundl\AppData\Local\Microsoft\WindowsApps\py.exe`; this launcher is working and should not be disabled.
- **Verified shortcuts:** `where.exe python3` returns `C:\Users\gundl\AppData\Local\Python\bin\python3.exe`; `python --version` returns Python 3.12.10; `where.exe python` returns `C:\Users\gundl\AppData\Local\Python\bin\python.exe`.
- **Resolution:** The plain `python` command now resolves to the Python Installation Manager shortcut rather than the Microsoft Store alias.
- **Next exact action:** From `C:\Users\gundl\source\repos\snowflake-dbt`, create `.venv` using `py -3.12 -m venv .venv`; verify its interpreter and pip using the explicit `.venv\Scripts` paths, then activate it.
- **Daily detail:** `daily-learning/Day-02-Local-Development-Setup.md`.


#### Day 2 progress update — virtual environment created

- **Repository path:** `C:\Users\gundl\source\repos\snowflake-dbt`.
- **Environment creation:** `py -3.12 -m venv .venv` completed without an error.
- **Verification:** `.\.venv\Scripts\python.exe --version` returned Python 3.12.10.
- **Package installer:** `.\.venv\Scripts\python.exe -m pip --version` returned pip 25.0.1 from the repository-local `.venv\Lib\site-packages`.
- **Activation issue:** `.\.venv\Scripts\Activate.ps1` was blocked by the current PowerShell execution policy. This does not invalidate the environment. We will not weaken machine-wide policy; either invoke the environment interpreter explicitly or, if permitted, use a temporary Process-scope `RemoteSigned` policy for the current PowerShell session only.
- **Next exact action:** Select an activation approach, then inspect the existing repository contents and ignore rules before adding `.venv/` to `.gitignore`.
- **Daily detail:** `daily-learning/Day-02-Local-Development-Setup.md`.


#### Day 2 progress update — virtual environment activated successfully

- **Activation:** Accepted the temporary Process-scope PowerShell execution-policy change and successfully ran `.\.venv\Scripts\Activate.ps1`.
- **Visible confirmation:** PowerShell prompt changed to `(.venv)`.
- **Python:** `py --version` returned Python 3.12.10.
- **pip:** `py -m pip --version` returned pip 25.0.1 from `C:\Users\gundl\source\repos\snowflake-dbt\.venv\Lib\site-packages\pip`, confirming pip is associated with the project environment.
- **Security note:** The execution-policy setting was scoped to the current PowerShell process, not changed machine-wide.
- **Next exact action:** In the activated terminal, verify `python --version`, `python -m pip --version` and `where.exe python`; then inspect repository contents and existing `.gitignore` rules before adding the virtual-environment ignore pattern.
- **Daily detail:** `daily-learning/Day-02-Local-Development-Setup.md`.


#### Day 2 progress update — activated Python resolution verified

- With `(.venv)` active, `where.exe python` listed the project interpreter first: `C:\Users\gundl\source\repos\snowflake-dbt\.venv\Scripts\python.exe`, followed by the global Python shortcut at `C:\Users\gundl\AppData\Local\Python\bin\python.exe`.
- `python -m pip --version` returned pip 25.0.1 from the repository-local `.venv\Lib\site-packages`.
- `python --version` returned Python 3.12.10.
- **Conclusion:** The active virtual environment is selected correctly; the global Python installation does not need to be removed.
- **Next exact action:** Inspect repository files and current Git status, then read any existing `.gitignore` before preserving its rules and adding the `.venv/` exclusion.
- **Daily detail:** `daily-learning/Day-02-Local-Development-Setup.md`.


#### Day 2 progress update — .gitignore created and verified

- **Initial finding:** The repository root did not contain a `.gitignore` file, so Git showed the local `.venv/` directory as untracked.
- **Change:** Created a root-level `.gitignore` with rules for Python bytecode/cache, virtual environments, test/quality-tool output, build artifacts, local environment files/secrets, editor files and OS metadata.
- **Secret-file rule:** `.env` and `.env.*` are ignored; `.env.example` is explicitly allowed for safe placeholders only. This is a guardrail, not a replacement for a secret manager.
- **Verification:** `Test-Path .gitignore` returned `True`; `git check-ignore -v .venv` returned `.gitignore:7:.venv/ .venv`; `git status --short` showed only `?? .gitignore`.
- **Conclusion:** The local virtual environment is now excluded from Git. The new ignore file is untracked and has not yet been committed.
- **Next exact action:** Review the current repository contents and agree on the minimal initial project directory structure before creating directories or installing dependencies.
- **Daily detail:** `daily-learning/Day-02-Local-Development-Setup.md`.


#### Day 2 progress update — Git workflow and initial Python project structure

- **GitHub authentication:** Configured Git Credential Manager (`manager`), verified version 3.1.0, and completed GitHub sign-in. HTTPS push succeeded.
- **Branch workflow:** Created and pushed `develop`, configured upstream tracking, then created `feature/DE-001-project-structure` for the initial project-structure work.
- **First commit:** Staged and reviewed `.gitignore`, committed it as `e363a91` (`chore: add Python and local environment gitignore rules`), and pushed it to `origin/develop`. Verified the local branch is up to date and the working tree is clean after the push.
- **Initial directories created on the feature branch:** `config/`, `data/sample/`, `scripts/`, `src/retail_data_platform/` and `tests/`.
- **Python package:** Created the empty `src/retail_data_platform/__init__.py` initializer. An empty initializer is valid; it marks the directory as a regular Python package.
- **Architecture rationale:** `src/` holds reusable application code; `tests/` holds automated checks; `data/sample/` is reserved for synthetic learning data; `config/` must not contain secrets. Defer `dbt/` until `dbt init` and `.github/workflows/` until the CI/CD phase.
- **Python packaging concept:** Because this is a `src/` layout, we will configure package discovery and an editable install using project packaging metadata rather than adding fragile working-directory or `sys.path` workarounds.
- **Cost/security:** No Azure or Snowflake resources have been provisioned. No credentials or real customer data belong in the repository.
- **Next:** Inspect the new files and Git status, establish packaging metadata, verify package imports in the virtual environment, then create the first small application module and automated test.
- **Daily detail:** [Day 2 — Local Development Setup](daily-learning/Day-02-Local-Development-Setup.md).


---

## Day 2 — Local development environment setup — COMPLETED

**Outcome:** A working Windows 11/Python development environment and an installable, tested Python project foundation are in place.

### Environment and repository
- Git for Windows 2.56.1.windows.2 installed and verified; global Git author identity configured with the GitHub noreply address.
- Repository cloned at `C:\\Users\\gundl\\source\\repos\\snowflake-dbt`; GitHub HTTPS authentication configured through Git Credential Manager.
- Python 3.12.10 installed and verified.
- Repository-local `.venv` created and activated. PowerShell activation used a temporary Process-scope execution-policy setting; no machine-wide policy was weakened.
- Root `.gitignore` excludes virtual environments, Python caches/build artifacts, local environment files and editor/OS files. `.venv` ignore behavior was verified.
- Created the initial `config/`, `data/sample/`, `scripts/`, `src/retail_data_platform/` and `tests/` structure.
- Created and pushed `develop`; created short-lived `feature/DE-001-project-structure`. The initial `.gitignore` commit `e363a91` was pushed to `develop`.

### Python packaging and implementation
- Added root `pyproject.toml` using setuptools, a `src/` package layout, Python 3.12 requirement, pytest development dependency and pytest discovery settings.
- Installed the package in editable mode and verified that imports resolve to `src/retail_data_platform/`.
- Implemented initial customer-ID validation and UTF-8 file-reading modules with logging and explicit error propagation.
- Added run-context management with separate UUID-based run IDs and correlation IDs using `ContextVar`.
- Implemented structured JSON logging, environment-based log levels (DEV DEBUG, UAT INFO, PROD WARNING), console output and rotating local log files.
- Added a context filter that enriches log records with both run and correlation IDs.
- Demonstrated two concurrent pipeline tasks with distinct run IDs and a shared correlation ID.

### Final automated verification
Command: `python -m pytest`

**Verified result: 29 passed in 0.14s.**

Coverage includes customer-ID validation, missing-file handling, logging configuration and JSON formatting, run/correlation ID generation and lifecycle, and asynchronous context isolation.

### Day 2 exit criteria
- [x] Local Python development environment operational.
- [x] Git repository and branch workflow established.
- [x] Python package metadata and editable installation verified.
- [x] Initial modules and automated tests in place.
- [x] Structured logging and execution context demonstrated.
- [x] Full current test suite passes (29 tests).

**Scope clarification:** This is the local engineering foundation, not a claim that production observability is finished. Sensitive-data masking, centralized monitoring, cross-service trace propagation, pipeline audit metrics, alerting and runbooks will be added when the end-to-end platform is implemented. No paid Azure or Snowflake resources were provisioned during Day 2.

**Next:** Day 3 — build the first customer CSV ETL pipeline using synthetic data: extract records, validate business rules, route accepted/rejected records, write outputs and test the complete workflow. Day 3 has not yet started.


## 13. Learning restart agreement — 2026-12-14

The learner has explicitly restarted the learning sequence from the beginning while preserving all existing repository code, commits and learning history. The restart is a curriculum reset, not a destructive repository reset.

- **Study capacity:** Approximately 2 hours per day.
- **Source of truth for the full syllabus:** [End-to-End Enterprise Data Engineering Curriculum](docs/END_TO_END_CURRICULUM.md).
- **Sequence:** Phase 1, Lesson 1. Do not skip ahead based on prior work.
- **Lesson workflow:** Explain concepts and business purpose; show architecture and alternatives; make and explain a project decision; implement the practical work; validate it; document it.
- **GitHub requirement:** Every lesson's useful concepts and project artefacts must be documented in the repository. Each learning day requires a daily note and a master-journal update, followed by reviewed commit/push and verification.
- **Questions:** The learner may pause at any point to ask questions. Resume from the exact interrupted concept or implementation step.
- **Existing work:** The Python project foundation, tests, logging and customer CSV ETL are preserved as historical foundation. They are not treated as completed lessons in the restarted sequence unless revisited and assessed.
- **Future direction:** After the core data engineering platform is implemented and validated, plan a separate AI extension. Candidate use cases include governed natural-language analytics, RAG over approved documents, semantic document search and AI-assisted data-quality/incident analysis. No AI services or extra costs are to be introduced before a separate design and approval.
- **Budget:** Free-only. No paid upgrade, spending-limit removal or potentially billable cloud deployment without explicit explanation and approval.
- **Current status:** Restart baseline documented; Phase 1, Lesson 1 has not yet begun.
- **Next exact action:** Begin Phase 1, Lesson 1 — define data engineering, distinguish the data engineering lifecycle from SDLC, and map the retail business scenario's data flow. Record the lesson in a new daily-learning entry and this journal.


### Restart Day 01 — Data engineering and the data lifecycle (in progress)
- **Date:** 2026-12-14.
- **Curriculum:** Phase 1, Lesson 1.
- **Topics introduced:** Definition and business purpose of data engineering; data engineering lifecycle; retail order example; distinction between data engineering lifecycle and SDLC; continuous engineering responsibilities.
- **Daily learning note:** [Day 01 — Data Engineering Lifecycle](daily-learning/Day-01-Data-Engineering-Lifecycle.md).
- **Status:** In progress. Learner knowledge-check answers and assessment are pending.
- **Implementation status:** This first lesson is conceptual. No cloud services have been provisioned and no new pipeline has been claimed as implemented.
- **Next exact action:** Review the learner's answers to the five knowledge-check questions in the daily note, clarify any gaps, and then map the retail business scenario and source-system inventory.
