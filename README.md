# Marimo Reusable Functions

Define and share functions and classes across marimo notebooks.

## Overview

This project demonstrates how to create reusable functions and classes in marimo notebooks and import them into other notebooks. Functions and classes defined with marimo decorators can be called across files and projects.

## Usage

Start with the notebooks to understand the patterns:

- **notebooks/notebook_defs.py** - Define reusable functions and classes using @app.function and @app.class_definition decorators
- **notebooks/notebook_calls.py** - Import and call the defined functions and classes from another notebook

## Running

Run notebooks with marimo:

```bash
marimo run notebooks/notebook_defs.py
marimo run notebooks/notebook_calls.py
```

Or execute as Python scripts:

```bash
python notebooks/notebook_defs.py
python notebooks/notebook_calls.py
```

