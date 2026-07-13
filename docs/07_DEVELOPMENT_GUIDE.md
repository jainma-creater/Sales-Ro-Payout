# Sales RO Payout V2

# Development Guide

Version: 2.0

---

# Purpose

This document defines the development workflow for the project.

Every contributor should follow these rules.

The objective is to maintain a clean, production-ready codebase.

---

# Development Philosophy

Build the application incrementally.

Never redesign completed modules unless fixing a confirmed bug.

Complete one module before starting the next.

Every commit should leave the project in a runnable state.

---

# Development Order

The implementation order is fixed.

Phase 1

Configuration

config/

Completed

---

Phase 2

Utilities

utils/

Completed

---

Phase 3

Readers

Current Phase

Files

base_reader.py

ro_reader.py

policy_reader.py

collection_reader.py

disb_reader.py

---

Phase 4

Business Services

Files

merge_service.py

mob_service.py

policy_service.py

fd_service.py

bounce_service.py

payout_service.py

---

Phase 5

Exporter

excel_export.py

---

Phase 6

FastAPI

Routes

Templates

Static

---

Phase 7

Testing

Unit Tests

Integration Tests

Regression Tests

---

# Git Workflow

Branch

main

↓

feature/readers

↓

feature/services

↓

feature/export

↓

merge

Never develop directly on production.

---

# Commit Messages

Use descriptive commit messages.

Examples

git commit -m "Add RO Reader"

git commit -m "Complete Merge Service"

git commit -m "Add Excel Export"

Avoid

git commit -m "Update"

git commit -m "Fix"

git commit -m "Changes"

---

# Pull Request Checklist

Before merging

✓ Project runs

✓ Tests pass

✓ No duplicate logic

✓ No unused imports

✓ Logging added

✓ Type hints

✓ Docstrings

✓ No hardcoded values

---

# Coding Workflow

When adding a new feature

Step 1

Update documentation if required.

↓

Step 2

Implement code.

↓

Step 3

Write tests.

↓

Step 4

Run tests.

↓

Step 5

Commit.

---

# Error Handling

Raise meaningful exceptions.

Do not swallow exceptions.

Always include context in error messages.

Bad

except:
    pass

Good

except Exception as e:
    raise ValidationError(
        f"Unable to load RO file: {e}"
    )

---

# Logging

Every major step should log.

Example

RO Reader Started

RO Reader Completed

Policy Loaded

Merge Completed

Export Started

Export Completed

Use Logger.

Never use print().

---

# Code Review Checklist

Architecture unchanged

Reader only reads

Service only calculates

Exporter only formats

No circular imports

No duplicated code

No hardcoded column names

No hardcoded sheet names

Business rules come from

business_rules.py

Column names come from

schema.py

Aliases come from

column_aliases.py

---

# Performance Guidelines

Read each Excel file once.

Avoid nested loops.

Prefer

merge()

groupby()

vectorized operations

Avoid

iterrows()

unless absolutely necessary.

---

# Feature Requests

If a new monthly format arrives

Update

column_aliases.py

or

the specific Reader.

Do not modify

Services

unless the business rule changes.

---

# Bug Fix Process

Reproduce bug.

Write failing test.

Fix bug.

Run tests.

Commit.

---

# Definition of Done

A feature is complete only when

✓ Code implemented

✓ Tests added

✓ Documentation updated

✓ Logging added

✓ No lint errors

✓ Project runs successfully

---

# Long-Term Goals

Support new monthly formats without changing business logic.

Maintain backward compatibility.

Keep each file focused on a single responsibility.

Preserve the frozen architecture.