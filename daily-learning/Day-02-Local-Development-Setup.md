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
