# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the Application

```bash
python app.py
```

## Pre-commit Hooks

```bash
pip install pre-commit
pre-commit install          # register hooks after cloning
pre-commit run --all-files  # run manually on all files
```

Hooks: `black` (formatting), `flake8` (lint, max-line-length=88), plus trailing-whitespace, end-of-file, and YAML checks.

## Architecture

Single-file Python application ([app.py](app.py)). The `App` class holds metadata (`name`, `version`, `author`) and exposes a `run()` method. No external dependencies beyond the standard library.
