# Sales RO Payout V2

# Project Structure

Version: 2.0

---

# Purpose

This document explains the complete repository structure.

Every folder has exactly one responsibility.

No folder should contain code that belongs to another layer.

---

# Repository

sales-ro-payout-v2/

```
app.py

requirements.txt

README.md

.gitignore

docs/

config/

utils/

readers/

services/

exporters/

templates/

static/

tests/

input/

output/

logs/
```

---

# Root Files

## app.py

Application entry point.

Responsibilities

✓ FastAPI Initialization

✓ Routes

✓ File Upload

✓ File Download

✓ Dependency Injection

Must NOT contain

Business Logic

Excel Parsing

Calculations

---

## requirements.txt

Python dependencies.

---

## README.md

Project documentation.

Installation

Running

Folder structure

Features

---

## .gitignore

Ignore

```
__pycache__/

*.pyc

.env

logs/

output/

temp/

.vscode/
```

---

# docs/

Purpose

Project documentation.

Contains

```
01_PROJECT_OVERVIEW.md

02_ARCHITECTURE.md

03_BUSINESS_RULES.md

04_FILE_FORMATS.md

05_COLUMN_MAPPING.md

06_PROJECT_STRUCTURE.md

07_DEVELOPMENT_GUIDE.md

08_CODING_STANDARDS.md

09_TESTING_GUIDE.md

COPILOT_INSTRUCTIONS.md
```

---

# config/

Purpose

Application configuration.

Contains

```
constants.py

settings.py

business_rules.py

schema.py

column_aliases.py
```

Never write business logic here.

---

# utils/

Purpose

Reusable helper functions.

Contains

```
column_mapper.py

validator.py

name_matcher.py

date_helper.py

excel_helper.py

logger.py
```

Never calculate payout.

---

# readers/

Purpose

Read Excel files.

Convert to canonical schema.

Return DataFrame.

Contains

```
base_reader.py

ro_reader.py

disb_reader.py

policy_reader.py

collection_reader.py
```

Never calculate incentives.

---

# services/

Purpose

Business calculations.

Contains

```
merge_service.py

mob_service.py

policy_service.py

fd_service.py

bounce_service.py

payout_service.py
```

This folder contains ALL business logic.

---

# exporters/

Purpose

Export Excel.

Contains

```
excel_export.py
```

Only formatting.

Never calculate payout.

---

# templates/

Purpose

Jinja2 HTML templates.

Contains

```
index.html

result.html

error.html
```

---

# static/

Purpose

Frontend assets.

Contains

```
css/

js/

images/
```

---

# tests/

Purpose

Unit testing.

Contains

```
test_ro_reader.py

test_disb_reader.py

test_policy_reader.py

test_collection_reader.py

test_merge_service.py

test_policy_service.py

test_payout_service.py
```

---

# input/

Purpose

Temporary uploaded files.

Should not be committed.

---

# output/

Purpose

Generated payout reports.

Should not be committed.

---

# logs/

Purpose

Application logs.

Should not be committed.

---

# Layer Dependency

```
config

↓

utils

↓

readers

↓

services

↓

exporters

↓

FastAPI
```

Dependencies only flow downward.

Example

Service

✓ can use Readers

Reader

✗ cannot call Service

---

# Development Rules

Every file

One responsibility

Every class

One responsibility

Every function

One responsibility

No duplicated logic.

No circular imports.

No business logic in Readers.

No formatting in Services.

No calculations in Exporters.

---

# Status

Repository structure is LOCKED.

No folder names should change.

No file names should change.

New functionality should fit into the existing structure whenever possible.