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

## 4. Next steps — pending

1. Configure global Git author name and email. Use a GitHub-verified email or GitHub-provided noreply address if email privacy is preferred. Never use a password or access token as the Git email.
2. Clone `https://github.com/Venkateswarlu1506/snowflake-dbt.git`.
3. Verify repository status and remote configuration.
4. Check Python installation.
5. Create and activate a project virtual environment.
6. Establish the initial project folder structure and `.gitignore`.
7. Create the first feature branch and practise the workflow.

## 5. Session progress

| Item | Status |
|---|---|
| Git installed | Complete |
| Git version verified | Complete |
| Git executable path verified | Complete |
| Git identity configured | Pending |
| Repository cloned locally | Pending |
| Python environment verified | Pending |
| Project structure created | Pending |
| Feature branch workflow practised | Pending |

---

**Current checkpoint:** Git for Windows 2.56.1.windows.2 is installed and available at `C:\Program Files\Git\cmd\git.exe`.