# Sales RO Payout V2

# Coding Standards

Version: 2.0

---

# Purpose

This document defines coding standards for the entire repository.

Every Python file must follow these standards.

---

# Python Version

Python 3.12+

---

# Style Guide

Follow

PEP8

Maximum line length

100 characters

Indentation

4 spaces

Never use tabs.

---

# Naming Convention

## Files

snake_case.py

Examples

ro_reader.py

policy_service.py

excel_export.py

---

## Classes

PascalCase

Examples

ROReader

PolicyService

ExcelExporter

DateHelper

---

## Functions

snake_case()

Examples

load()

calculate_mob()

merge_by_code()

normalize_name()

---

## Variables

snake_case

Examples

reference_date

policy_rate

fd_count

total_disbursement

---

## Constants

UPPER_CASE

Examples

MAX_PAYOUT

LAKH

YES

NO

---

# Folder Responsibility

config

↓

Configuration only

utils

↓

Reusable helpers

readers

↓

Read Excel

services

↓

Business Logic

exporters

↓

Excel Export

templates

↓

HTML

static

↓

CSS / JS

---

# Reader Rules

Readers must

Read Excel

Validate

Normalize

Return DataFrame

Readers must NEVER

Calculate Incentives

Merge Data

Lookup Policy

Write Excel

---

# Service Rules

Services contain ALL business logic.

Services must NEVER

Read Excel

Format Excel

Handle HTTP Requests

---

# Export Rules

Exporter only formats Excel.

Exporter never calculates values.

---

# FastAPI Rules

Routes must be thin.

Route

↓

Validate

↓

Call Service

↓

Return Response

Never write calculations inside routes.

---

# Pandas Standards

Preferred

merge()

groupby()

assign()

query()

vectorized operations

Avoid

iterrows()

unless necessary.

Avoid chained assignment.

Use

copy()

before modifying slices.

---

# Type Hints

Required on all public methods.

Example

def load(
    file_path: str,
) -> pd.DataFrame:

Example

def calculate_mob(
    doj: datetime,
    reference_date: datetime,
) -> int:

---

# Docstrings

Every public class

Every public function

Every module

must have docstrings.

Use Google style.

Example

"""
Load RO workbook.

Args:
    file_path:
        Excel file path.

Returns:
    Standardized DataFrame.
"""

---

# Imports

Order

Standard Library

↓

Third Party

↓

Local Project

Example

import os

import pandas as pd

from readers.base_reader import BaseReader

---

# Error Handling

Never

except:
    pass

Always

except Exception as e:
    raise ValidationError(
        f"Unable to load file: {e}"
    )

---

# Logging

Always use Logger.

Examples

logger.info()

logger.warning()

logger.error()

Never use

print()

---

# Configuration

Never hardcode

Column Names

Business Rules

Sheet Names

Constants

Use

schema.py

business_rules.py

column_aliases.py

settings.py

---

# Testing

Every Reader

↓

Unit Test

Every Service

↓

Unit Test

Every Bug

↓

Regression Test

---

# Performance

Read Excel once.

Avoid duplicate DataFrames.

Prefer vectorized operations.

Avoid unnecessary loops.

---

# Code Duplication

If code appears more than once

↓

Move it to utils/

Never duplicate business logic.

---

# Circular Imports

Avoid circular imports.

Dependency flow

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

app.py

---

# Definition of Clean Code

Readable

Small functions

One responsibility

No duplicate logic

No magic strings

No hardcoded numbers

Good naming

Strong typing

Proper logging

Meaningful exceptions

---

# Quality Checklist

Before every commit

✓ Project runs

✓ Tests pass

✓ No lint errors

✓ No duplicate logic

✓ No unused imports

✓ Type hints

✓ Docstrings

✓ Logging

✓ Updated documentation

---

# Golden Rule

If a new developer opens the repository for the first time, they should understand the code without needing verbal explanations.