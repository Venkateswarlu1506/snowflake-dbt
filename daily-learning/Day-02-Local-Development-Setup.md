# Day 2 — Local Development Environment Setup

**Project:** Enterprise Retail & E-commerce Data Platform  
**Repository:** [Venkateswarlu1506/snowflake-dbt](https://github.com/Venkateswarlu1506/snowflake-dbt)  
**Workstation:** Windows 11  
**Status:** In progress

---

## 1. Objectives

Prepare a professional local development workstation for the data engineering project:

- Install and verify Git for Windows.
- Configure Git author identity.
- Clone the GitHub repository.
- Verify Python and create an isolated virtual environment.
- Establish a maintainable project folder structure.
- Learn essential Git workflow commands and repository hygiene.

## 2. Git installation

### Initial check

Command:

```powershell
git --version
```

Initial result: PowerShell reported that `git` was not recognised. This indicated Git was either not installed or was not available through PATH.

### Installation

Installed Git for Windows using the official distribution:
https://git-scm.com/install/windows

Important installer setting: add Git to PATH so it can be used from the command line and third-party tools.

### Verification

Commands run in a fresh PowerShell session:

```powershell
git --version
where.exe git
```

Actual verified output:

```text
git version 2.56.1.windows.2
C:\Program Files\Git\cmd\git.exe
```

**Result:** Git is installed successfully and PowerShell can locate it.

## 3. Concepts learned

- Git is distributed version control software used to track source-code history, commits and branches.
- GitHub is a hosted collaboration platform for remote repositories, pull requests, reviews and automation.
- Git can work locally without a network connection; pushing and pulling with GitHub require connectivity.
- PATH allows Windows to locate executables such as `git.exe` when a command is entered in PowerShell or another terminal.

## 4. Git author identity

Configured the global Git author identity in PowerShell:

```powershell
git config --global user.name "Venkateswarlu1506"
git config --global user.email "157394764+Venkateswarlu1506@users.noreply.github.com"
git config --global --list
git config user.name
git config user.email
```

Actual verified output:

```text
user.name=Venkateswarlu1506
user.email=157394764+Venkateswarlu1506@users.noreply.github.com
```

The individual checks returned the same values. The GitHub-provided noreply address avoids exposing a personal email in commit metadata. These settings identify the author recorded in commits; they do not authenticate the user to GitHub.

## 5. Next steps — pending

1. Clone `https://github.com/Venkateswarlu1506/snowflake-dbt.git`.
3. Verify repository status and remote configuration.
4. Check Python installation.
5. Create and activate a project virtual environment.
6. Establish the initial project folder structure and `.gitignore`.
7. Create the first feature branch and practise the workflow.

## 6. Session progress

| Item | Status |
|---|---|
| Git installed | Complete |
| Git version verified | Complete |
| Git executable path verified | Complete |
| Git identity configured | Complete |
| Repository cloned locally | Complete — `C:\\Users\\gundl\\source\\repos\\snowflake-dbt` |
| Python environment verified | Pending |
| Project structure created | Pending |
| Feature branch workflow practised | Pending |

---

**Current checkpoint:** Git for Windows 2.56.1.windows.2 is installed and available at `C:\Program Files\Git\cmd\git.exe`. Global author name and GitHub noreply email are configured and verified.

## 7. Repository clone and verification

Cloned the GitHub repository into `C:\\Users\\gundl\\source\\repos\\snowflake-dbt` and entered that directory in PowerShell.

Commands and actual verification:

```powershell
git branch --show-current
# main

git status
# On branch main
# Your branch is up to date with 'origin/main'.
# nothing to commit, working tree clean

git remote -v
# origin  https://github.com/Venkateswarlu1506/snowflake-dbt.git (fetch)
# origin  https://github.com/Venkateswarlu1506/snowflake-dbt.git (push)
```

**Result:** Local clone exists, current branch is `main`, `origin` points to the intended GitHub repository, and the working tree is clean and synchronized with `origin/main` at the time of verification.

**Next exact action:** Check the installed Python launcher and interpreter with `py --version`, `python --version` and `where.exe python` from the repository directory.


## 8. Python installation — verified runtime

### Initial diagnosis

The following checks returned no installation directories and no Python-related PATH entries:

```powershell
Get-ChildItem "C:\Users\gundl\AppData\Local\Programs\Python" -ErrorAction SilentlyContinue
Get-ChildItem "C:\Program Files\Python*" -ErrorAction SilentlyContinue
$env:Path -split ';' | Where-Object { $_ -match 'Python' }
```

The commands produced no output. The initial `py --version` check also showed that the launcher was not yet available, and `python --version` invoked the Microsoft Store execution-alias message.

### Python Installation Manager configuration

Configured the Windows Python Installation Manager. The setup helper offered to enable Windows long-path support and add the global shortcuts directory:

`C:\Users\gundl\AppData\Local\Python\bin`

The manager configuration completed. The latest default runtime was not installed at that prompt; instead, the requested Python 3.12 runtime was installed explicitly.

### Runtime installation

Command:

```powershell
py install 3.12
```

Installer output confirmed:
- Python Installation Manager updated to 26.5.
- The signature for the official Windows runtime index was successfully verified.
- Python 3.12.10 was downloaded and extracted successfully.

### Verification

Commands and actual results:

```powershell
py -3.12 --version
# Python 3.12.10

py list
# Tag: 3.12[-64]
# Name: Python 3.12.10
# Managed By: PythonCore
# Version: 3.12.10
```

**Result:** Python 3.12.10 (64-bit) is installed and registered with the Python Installation Manager.

### Windows command-resolution issue

Command:

```powershell
where.exe python
```

Returned:

```text
C:\Users\gundl\AppData\Local\Microsoft\WindowsApps\python.exe
```

This indicates that the `python` command currently resolves to the WindowsApps execution alias, not necessarily the installed CPython executable. The version-specific launcher command `py -3.12` is verified and works.

**Next action:** Review Windows Settings → Apps → Advanced app settings → App execution aliases. Turn off the Microsoft Store aliases for `python.exe` and `python3.exe` if enabled. Open a fresh PowerShell session and verify:

```powershell
python --version
py -3.12 --version
where.exe python
```

If the plain `python` command still resolves incorrectly, inspect the Python Installation Manager's actual runtime paths and configure PATH based on those paths; do not guess an installation directory.

### Lessons learned

- A source archive such as `Python-3.12.16.tar.xz` is not a Windows executable installer.
- The Python Installation Manager can install a specific runtime version using `py install 3.12`.
- `py -3.12` can launch a managed runtime even when the plain `python` command is affected by a Windows execution alias.
- Verify both the runtime and command resolution; successful installation does not guarantee that every command resolves to the same executable.

### Current status

| Item | Status |
|---|---|
| Git installation and identity | Complete |
| Repository clone and remote verification | Complete |
| Python 3.12.10 (64-bit) installed | Complete |
| Python launcher verification | Complete |
| Plain `python` command resolution | In progress — WindowsApps alias currently returned |
| Project virtual environment | Not started |
| Dependency setup and project structure | Not started |

**Next exact action:** Disable the Microsoft Store Python execution aliases if enabled, reopen PowerShell, and verify `python --version`, `py -3.12 --version` and `where.exe python`. Then create the project virtual environment only after interpreter resolution is understood.


### Python command-resolution issue — resolved

After reviewing the Windows app execution aliases and configuring the Python Installation Manager shortcuts, the learner re-ran the checks in PowerShell.

Verified commands and results:

```powershell
py --version
# Python 3.12.10

py -3.12 --version
# Python 3.12.10

where.exe py
# C:\Users\gundl\AppData\Local\Microsoft\WindowsApps\py.exe

where.exe python3
# C:\Users\gundl\AppData\Local\Python\bin\python3.exe

python --version
# Python 3.12.10

where.exe python
# C:\Users\gundl\AppData\Local\Python\bin\python.exe
```

**Result:** Both the Python launcher and the plain `python` command work and report Python 3.12.10. The plain `python` command now resolves to the Python Installation Manager shortcut, not the Microsoft Store alias. The `py.exe` path under WindowsApps is functioning; do not disable it.

### Next hands-on step — create the project virtual environment

From PowerShell:

```powershell
cd C:\Users\gundl\source\repos\snowflake-dbt
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip --version
```

Using the environment's interpreter by its explicit path verifies the environment independently of global PATH settings. Next, activate it with ` .\.venv\Scripts\Activate.ps1 ` (without the leading space) and confirm that the prompt shows `(.venv)` and `python --version` reports Python 3.12.10. If PowerShell blocks activation, do not weaken machine-wide execution policy; report the exact error and use the explicit interpreter path while we diagnose it.

### Updated status

| Item | Status |
|---|---|
| Git installation and identity | Complete |
| Repository clone and remote verification | Complete |
| Python 3.12.10 installation | Complete |
| `py`, `python` and `python3` command checks | Complete |
| Project virtual environment | Next step — not yet verified |
| Dependency setup and project structure | Not started |


## 9. Project virtual environment — created and verified

From the repository directory `C:\Users\gundl\source\repos\snowflake-dbt`, ran:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip --version
```

Verified output:

```text
Python 3.12.10
pip 25.0.1 from C:\Users\gundl\source\repos\snowflake-dbt\.venv\Lib\site-packages\pip (python 3.12)
```

**Result:** The repository-local virtual environment exists, and its Python interpreter and pip are working.

### PowerShell activation policy

Attempted:

```powershell
.\.venv\Scripts\Activate.ps1
```

PowerShell returned a `PSSecurityException` stating that script execution is disabled on this system. This is a PowerShell execution-policy restriction, not a virtual-environment creation or Python installation failure.

**Safe options:**
- The environment can be used without activation by invoking `.\.venv\Scripts\python.exe` and `.\.venv\Scripts\python.exe -m pip` explicitly.
- If activation is preferred, a temporary, current-process-only policy can be set with `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`, then run `.\.venv\Scripts\Activate.ps1`. This does not persist after that PowerShell process closes. If organizational Group Policy prevents the change, do not attempt to override it; use the explicit interpreter path.

Do not change LocalMachine or CurrentUser execution policy just to activate this project environment.

### Current setup status

| Item | Status |
|---|---|
| Git installation and identity | Complete |
| Repository clone and remote verification | Complete |
| Python 3.12.10 installation and command resolution | Complete |
| `.venv` creation | Complete |
| Virtual environment Python and pip verification | Complete |
| PowerShell activation | Blocked by current execution policy; workaround documented |
| `.gitignore` protection for `.venv/` | Pending |
| Project structure and feature branch practice | Pending |

**Next exact action:** Choose either explicit interpreter usage or the temporary Process-scope activation approach. Then inspect the repository's existing files before creating or editing `.gitignore`, ensuring we preserve any existing ignore rules.


### PowerShell activation — successful

The temporary Process-scope execution-policy change was accepted, and the learner successfully activated the environment:

```powershell
.\.venv\Scripts\Activate.ps1
py --version
# Python 3.12.10
py -m pip --version
# pip 25.0.1 from C:\Users\gundl\source\repos\snowflake-dbt\.venv\Lib\site-packages\pip (python 3.12)
```

The PowerShell prompt displayed `(.venv)`, confirming activation. The pip path confirms package installation is targeting this repository's virtual environment. The Process-scope execution-policy setting applies only to the current PowerShell process; it is not a permanent machine-wide policy change.

**Next verification:** While `(.venv)` is visible, run `python --version`, `python -m pip --version` and `where.exe python` to confirm the standard commands resolve to the environment. Then inspect the repository and existing `.gitignore` before adding any ignore rules for `.venv/`.


### Activated Python command resolution — verified

With `(.venv)` visible in PowerShell, ran:

```powershell
where.exe python
python -m pip --version
python --version
```

Actual output:

```text
C:\Users\gundl\source\repos\snowflake-dbt\.venv\Scripts\python.exe
C:\Users\gundl\AppData\Local\Python\bin\python.exe
pip 25.0.1 from C:\Users\gundl\source\repos\snowflake-dbt\.venv\Lib\site-packages\pip (python 3.12)
Python 3.12.10
```

**Interpretation:** Windows lists both matching Python executables. The project virtual-environment interpreter appears first in the search order, and pip's installation path is inside this repository's `.venv`. The activated environment is therefore selected correctly. The global Python shortcut can remain installed.

**Next exact action:** Inspect the repository with `Get-ChildItem -Force`, `git status --short` and `Test-Path .gitignore`. If the ignore file exists, read it before editing so existing rules are preserved. Ensure `.venv/` is ignored before adding project files.


## 10. Repository hygiene — .gitignore created and verified

### Initial diagnosis

The repository did not contain a `.gitignore` file:

```powershell
Test-Path .gitignore
# False
```

Git therefore reported the local virtual environment as untracked:

```text
?? .venv/
```

### Ignore rules added

Created `.gitignore` in the repository root. It excludes:

- Python bytecode and cache files.
- Local virtual environments, including `.venv/`.
- Test, lint and type-check caches and coverage output.
- Python build and packaging artifacts.
- Local environment files and secrets (`.env`, `.env.*`), while allowing a safe `.env.example`.
- Local editor and operating-system files.

### Verification

Commands:

```powershell
Test-Path .gitignore
git check-ignore -v .venv
git status --short
```

Actual verified results:

```text
True
.gitignore:7:.venv/     .venv
?? .gitignore
```

**Result:** Git correctly ignores the repository-local virtual environment. The only item shown by `git status --short` is the new `.gitignore` file, which is expected before it is staged and committed. No commit has been made yet.

### Engineering notes

- A virtual environment is local, machine-specific generated state; it should be recreated rather than committed.
- Dependency declarations and lock files (when introduced) belong in version control; installed packages inside `.venv/` do not.
- Ignore rules reduce accidental exposure of local configuration, but they are not a substitute for secret management. Never place credentials in source control.
- The `.env.example` exception is intended for placeholder variable names and non-secret examples only.

**Next exact action:** Review the existing repository files and agree on a minimal initial folder structure before creating directories or installing project dependencies.


## 11. Git branching, authentication and first commit — verified

### Branch workflow
- Created local integration branch `develop` from `main`.
- Configured Git Credential Manager as the global HTTPS credential helper with `git config --global credential.helper manager`.
- Verified Git Credential Manager version 3.1.0 and completed GitHub sign-in.
- Pushed `develop` to GitHub and configured upstream tracking with `git push -u origin develop`.
- Created short-lived feature branch `feature/DE-001-project-structure` from `develop`.

### First repository-hygiene commit
- Staged and reviewed `.gitignore` using `git add .gitignore` and `git diff --cached`.
- Committed with message: `chore: add Python and local environment gitignore rules`.
- Commit: `e363a91`.
- Pushed successfully to `origin/develop`.
- Verified `git status`: branch up to date with `origin/develop`; working tree clean.
- Verified `git log -1 --oneline`: `e363a91 (HEAD -> develop, origin/develop)`.

### Concepts
- `git add` stages selected changes; `git diff --cached` reviews the staged snapshot; `git commit` records it locally; `git push` publishes it to the remote.
- Git Credential Manager handles HTTPS authentication; Git author name/email only identify commit attribution.
- A feature branch isolates a unit of work for review and merge into the integration branch.

## 12. Initial project structure — created

Created these directories on `feature/DE-001-project-structure`:

```text
config/
data/sample/
scripts/
src/retail_data_platform/
tests/
```

Existing repository content also includes `daily-learning/`, `.gitignore`, `README.md` and `PROJECT_LEARNING_JOURNAL.md`.

**Design rationale**
- `config/`: non-secret configuration and safe examples.
- `data/sample/`: synthetic learning datasets only.
- `scripts/`: operational and developer utilities.
- `src/retail_data_platform/`: reusable Python application package.
- `tests/`: automated tests.
- Defer `dbt/` until its supported scaffold is generated with `dbt init`; defer `.github/workflows/` until CI/CD is introduced.
- No cloud resources or paid services have been provisioned during local setup.

## 13. Python package initializer — created

Created the empty file:

```text
src/retail_data_platform/__init__.py
```

This marks `retail_data_platform` as a regular Python package. An empty initializer is valid; package-level exports and initialization code will be added only when needed.

### Python import and src-layout concept
- A Python module is generally a `.py` file that can be imported.
- A package organizes related modules into a namespace.
- In a `src/` layout, the source package is not automatically importable just because the terminal is at the repository root. We will configure the project correctly with packaging metadata (such as `pyproject.toml`) and an editable installation rather than relying on fragile path manipulation.
- The `tests/` directory will hold automated checks separate from application code.

## 14. Updated checkpoint

| Item | Status |
|---|---|
| Git, GitHub authentication and remote | Complete |
| `develop` branch pushed and tracking remote | Complete |
| `.gitignore` committed and pushed | Complete — `e363a91` |
| Feature branch created | Complete — `feature/DE-001-project-structure` |
| Initial directories created | Complete |
| `__init__.py` created | Complete |
| Python package/import behavior | Introduced; hands-on verification pending |
| Packaging metadata and editable install | Pending |
| First application module and automated test | Pending |

**Next exact action:** Inspect the new file and Git changes, then add project packaging metadata and verify imports through an editable installation before writing business logic.


---

## 15. Python project configuration and editable installation — verified

Created the project packaging metadata in the repository-root `pyproject.toml`.

Key configuration:
- Build backend: setuptools.
- Package source layout: `src/`.
- Project name: `retail-data-platform`.
- Version: `0.1.0`.
- Minimum Python version: `3.12`.
- Development extra: `pytest>=8`.
- Pytest discovery configured for the `tests/` directory and `test_*.py` files.

Installed the project in editable mode from the activated virtual environment:

```powershell
python -m pip install -e .
python -m pip install -e ".[dev]"
```

**Verified result:** Installation completed successfully, and importing `retail_data_platform` resolved to the package under `src/retail_data_platform/__init__.py`. Pytest and its dependencies were installed in the project virtual environment.

**Concept:** An editable installation makes the local source package importable without copying it into site-packages on every code change. The project metadata declares how the package is built and which Python version/dependencies it expects.

## 16. Initial application modules and automated tests

Created and exercised the first reusable application modules:

- `customer_validation.py`: validates that a customer ID is a string containing at least one non-whitespace character.
- `file_handler.py`: reads a UTF-8 customer file, logs the operation, and logs/re-raises file-not-found and permission errors.
- `run_context.py`: manages execution context using Python `ContextVar`, with separate run ID and correlation ID values, UUID generation, set/get/reset operations, and typed context tokens.
- `logging_config.py`: configures environment-dependent log levels, console and rotating-file handlers, structured JSON formatting, and a logging context filter that attaches run and correlation IDs.
- `scripts/run_concurrent_demo.py`: demonstrates two asynchronous pipeline executions with independent run IDs and a shared correlation ID.
- Automated tests are maintained under `tests/`.

### Test verification

Final command:

```powershell
python -m pytest
```

Final verified result:

```text
collected 29 items
29 passed in 0.14s
```

The 29 tests cover customer-ID validation, missing-file handling, logging configuration/JSON formatting, and run/correlation context generation, set/get/reset behavior and asynchronous task isolation.

### Concurrent logging demonstration

Ran:

```powershell
python scripts\\run_concurrent_demo.py
```

**Observed result:** Both simulated pipelines completed. Their JSON log records contained:
- Different `run_id` values for CUSTOMER_PIPELINE and ORDER_PIPELINE.
- The same `correlation_id` across both pipelines.
- Structured fields including UTC timestamp, severity, logger, message, module, function and source line.

This verifies context propagation for the demonstrated asyncio workflow. It is a local learning demonstration, not yet cross-service tracing across ADF, ADLS, Snowflake or dbt.

## 17. Day 2 completion summary

| Area | Final status |
|---|---|
| Git for Windows and author identity | Complete |
| GitHub clone, remote and authentication | Complete |
| `develop` and feature branch workflow | Practised |
| Python 3.12.10 | Installed and verified |
| Project `.venv` | Created and activated |
| `.gitignore` | Created; virtual environment and local artifacts ignored |
| Initial project folders and `src/` package | Created |
| `pyproject.toml` and editable install | Complete |
| Initial Python modules | Implemented |
| Pytest setup and automated tests | Complete — 29 passed |
| Structured JSON logging | Implemented |
| Run ID and correlation ID context | Implemented and demonstrated |
| Azure/Snowflake resources | Not provisioned; intentionally deferred |

### Important scope note

The logging work completed here is a foundational local implementation. Production observability still requires additional capabilities when the platform is integrated: sensitive-data masking, centralized log collection, service-to-service trace propagation, pipeline audit/metrics, alerting, access controls and operational runbooks. These are deliberately deferred until the real ingestion workflow and cloud services provide the necessary context.

No paid Azure or Snowflake resources were provisioned during Day 2.

## 18. Day 2 exit criteria — met

Day 2 is considered complete because the local development environment is usable, the Python project is installable, core modules can be imported, automated tests pass, and structured logs demonstrate independent run IDs with a shared correlation ID.

**Next learning session:** Day 3 — implement the first customer CSV ETL pipeline. The planned first increment is to read synthetic customer records, apply explicit validation rules, separate accepted and rejected rows, write output files, and test the pipeline. Day 3 implementation has not been recorded as completed in this document.
