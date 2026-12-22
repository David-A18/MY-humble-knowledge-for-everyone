---
type: How-to Guide
title: Verify which Python environment a project uses
description: Create a virtual environment and use its interpreter for package management and diagnostics.
tags: [python, virtual-environments, troubleshooting]
status: draft
audience: Developers setting up Python projects
maintainer: unassigned
sources:
  - id: python-venv
    title: Python 3.13 venv reference
    resource: https://docs.python.org/3.13/library/venv.html
  - id: ubuntu-venv
    title: Ubuntu Python virtual environment prerequisites
    resource: https://documentation.ubuntu.com/sphinx-stack/latest/how-to/build-and-preview/
---

# Verify which Python environment a project uses

Use a virtual environment to isolate a project's installed packages. Create
it from the Python version the project expects. The environment inherits
that interpreter's version.[^python-venv]

```bash
python -m venv .venv
```

## Check the interpreter and pip

Use the environment's executable directly. This works without activation
and helps when a shell, editor, or CI runner resolves a different
`python` on its path.[^python-venv]

On Linux or macOS:

```bash
.venv/bin/python -c 'import sys; print(sys.executable); print(sys.prefix != sys.base_prefix)'
.venv/bin/python -m pip --version
```

On Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -c 'import sys; print(sys.executable); print(sys.prefix != sys.base_prefix)'
.\.venv\Scripts\python.exe -m pip --version
```

Expect the executable and pip package location to point inside `.venv`,
and the prefix comparison to print `True`. If a dependency is missing
when the application runs, check `sys.executable` from the application
process and compare it with the installer interpreter. Use the same
environment executable for installs and execution.[^python-venv]

When moving the project to another machine or path, recreate the
environment and reinstall dependencies from the project's dependency
files. Installed scripts can contain absolute paths to the original
environment.[^python-venv]

## Recover from a missing ensurepip module on Ubuntu

If Ubuntu's system Python reports that `ensurepip` is unavailable during
creation, install `python3-venv` through APT for the distribution's default
interpreter. For a separately installed Python version, check which
version-specific package provides venv support. Create a fresh environment
after installing the prerequisite.[^ubuntu-venv][^python-venv]

## Verification

A disposable environment created with Python 3.13.17 on Windows printed
`True` for the prefix comparison. Its explicit interpreter reported pip
under `.venv\Lib\site-packages`.

On Ubuntu under WSL with Python 3.14.4, the initial creation reported
missing `ensurepip`. A separate run with `--without-pip` verified the
executable path and prefix comparison. The APT recovery procedure was
reviewed against Ubuntu's documentation.

## Related links

- [Bootstrap and bootstrapping](bootstrap-and-bootstrapping.md)
- [Programming languages](index.md)
- [Repository home](../../README.md)

[^python-venv]: [Python 3.13 venv reference](https://docs.python.org/3.13/library/venv.html).
[^ubuntu-venv]: [Ubuntu Python virtual environment prerequisites](https://documentation.ubuntu.com/sphinx-stack/latest/how-to/build-and-preview/).
