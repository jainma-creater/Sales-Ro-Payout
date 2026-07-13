# docs/02_ARCHITECTURE.md

# Sales RO Payout V2 Architecture

Version: 2.0

---

# Architecture Principle

Sales RO Payout V2 is an ETL application.

Extract

↓

Transform

↓

Calculate

↓

Export

The architecture is frozen.

Do not redesign folders or module responsibilities.

---

# Repository Structure

sales-ro-payout-v2/

app.py

requirements.txt

README.md

config/

utils/

readers/

services/

exporters/

templates/

static/

tests/

docs/

input/

output/

---

# Layer 1

Configuration

Folder

config/

Purpose

Contains application configuration only.

No calculations.

Files

constants.py

settings.py

schema.py

business_rules.py

column_aliases.py

---

# Layer 2

Utilities

Folder

utils/

Purpose

Reusable helper functions.

No business calculations.

Files

column_mapper.py

validator.py

name_matcher.py

date_helper.py

excel_helper.py

logger.py

---

# Layer 3

Readers

Folder

readers/

Purpose

Read Excel.

Return standardized DataFrames.

Readers NEVER calculate payout.

Readers NEVER merge files.

Readers NEVER lookup policy.

Files

base_reader.py

ro_reader.py

disb_reader.py

collection_reader.py

policy_reader.py

---

# Layer 4

Business Services

Folder

services/

Purpose

Contains ALL business logic.

Files

merge_service.py

mob_service.py

policy_service.py

fd_service.py

bounce_service.py

payout_service.py

---

# Layer 5

Export

Folder

exporters/

Purpose

Create Excel.

Formatting only.

No calculations.

Files

excel_export.py

---

# Layer 6

Presentation

FastAPI

Templates

Static

Purpose

Upload

Download

Progress

Errors

---

# Application Flow

User Upload

↓

Validation

↓

Readers

↓

Merge Service

↓

MOB Service

↓

Policy Service

↓

FD Service

↓

Bounce Service

↓

Excel Export

↓

Download

---

# Reader Flow

Excel

↓

Read Workbook

↓

Detect Sheet

↓

Map Columns

↓

Validate Columns

↓

Normalize Data

↓

Return DataFrame

---

# Merge Flow

RO

+

Disbursement

↓

Match by Code

↓

Match by LO User Name

↓

Match by Normalized Name

↓

Merged Dataset

---

# Calculation Flow

Merged Dataset

↓

MOB

↓

Policy Lookup

↓

Disbursement Incentive

↓

FD Incentive

↓

Bounce

↓

Clawback

↓

Cap

↓

Final Amount

---

# Export Flow

Final DataFrame

↓

Excel Writer

↓

Formatting

↓

Auto Width

↓

Freeze Pane

↓

Currency Format

↓

Download

---

# Design Rules

One responsibility per file.

One responsibility per class.

One responsibility per method.

Maximum practical file size:

250–300 lines.

Avoid duplicate logic.

Avoid hardcoded column names.

Avoid print().

Always use Logger.

---

# Future Extension

Future monthly Excel formats must only require changes in

config/column_aliases.py

or

specific readers.

Business services should never require modification for new monthly file layouts.

---

# Architecture Status

LOCKED

No structural changes unless a critical defect is discovered.