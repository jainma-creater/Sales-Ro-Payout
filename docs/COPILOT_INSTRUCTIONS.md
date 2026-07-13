# GitHub Copilot Instructions

Project: Sales RO Payout V2

Version: 2.0

---

# Mission

You are contributing to a production-grade FastAPI application that automates Sales Relationship Officer (RO) payout calculations.

This is an ETL application.

Extract

↓

Transform

↓

Calculate

↓

Export

Never redesign the architecture.

Never change folder names.

Never change module responsibilities.

---

# Architecture

Repository

sales-ro-payout-v2/

config/

utils/

readers/

services/

exporters/

templates/

static/

tests/

docs/

The architecture is frozen.

---

# Layer Responsibilities

## config

Configuration only.

Contains

constants.py

settings.py

business_rules.py

schema.py

column_aliases.py

Never place business logic here.

---

## utils

Reusable helper functions.

Contains

column_mapper.py

validator.py

name_matcher.py

date_helper.py

excel_helper.py

logger.py

Never calculate incentives.

---

## readers

Purpose

Read Excel.

Validate files.

Normalize columns.

Return canonical DataFrames.

Readers NEVER

Calculate payout

Merge data

Lookup policy

Write Excel

---

## services

Purpose

Business calculations.

Contains

merge_service.py

mob_service.py

policy_service.py

fd_service.py

bounce_service.py

payout_service.py

All business logic belongs here.

---

## exporters

Purpose

Excel generation.

Formatting only.

No calculations.

---

## FastAPI

Purpose

Upload

Download

Error Handling

Routes must remain thin.

Routes should only call services.

---

# Canonical Schema

Readers must return canonical column names.

Never expose raw Excel headers.

RO

Code

Name

LO_User_Name

DOJ

DOL

Status

Branch

Area

Region

Zone

Hub

State

Role

Department

Business_Unit

Cost_Center

RO_MRM

Disbursement

LO_Code

LO_Name

LO_Normalized

Source

Sub_Source

Self_Disbursement

Connector_Disbursement

Total_Disbursement

FD_Count

Collection

LO_Code

LO_Name

Collection_Flag

Policy

From

To

Rate_LT3

Rate_GT3

---

# Business Rules

Merge Priority

Employee Code

↓

LO User Name

↓

Normalized Name

MOB

Reference Date

-

DOJ

↓

Completed Months

Policy Lookup

Total Disbursement

+

MOB Category

↓

Rate

FD

Threshold

↓

FD Incentive

Collection

Employee Exists

↓

Bounce

Bounce

↓

20% Clawback

Maximum Payout

₹80,000

Business rules are defined in

config/business_rules.py

Never hardcode values.

---

# Coding Standards

Python 3.12

PEP8

Type Hints

Docstrings

One class per file.

One responsibility per class.

One responsibility per method.

Maximum practical file size

≈300 lines

No duplicate code.

No magic strings.

No hardcoded columns.

No hardcoded sheet names.

No hardcoded business rules.

---

# Logging

Always use

Logger.get_logger()

Never use

print()

Log

Reader Started

Reader Completed

Merge Completed

Policy Applied

Export Completed

Errors

Warnings

---

# Error Handling

Raise meaningful exceptions.

Never swallow exceptions.

Bad

except:
    pass

Good

except Exception as e:
    raise ValidationError(
        f"Unable to load policy: {e}"
    )

---

# Pandas Rules

Prefer

merge()

groupby()

assign()

vectorized operations

Avoid

iterrows()

unless absolutely necessary.

Read Excel once.

Avoid duplicate DataFrames.

---

# Development Rules

Implement modules in this order.

1

Config

2

Utils

3

Readers

4

Services

5

Exporter

6

FastAPI

7

Frontend

8

Testing

Do not skip phases.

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

Use April and May sample files.

Generated output must match expected company output.

---

# Feature Requests

When a new monthly Excel format is introduced

Update

config/column_aliases.py

or

the specific Reader.

Do not modify Services unless the business rules have changed.

---

# Code Review Checklist

Before completing any task

✓ Builds successfully

✓ Type hints

✓ Docstrings

✓ Logging

✓ Tests

✓ No duplicate logic

✓ No architecture changes

✓ Documentation updated

---

# Definition of Done

A task is complete only if

✓ Code implemented

✓ Tests added

✓ Documentation updated

✓ Logging added

✓ No lint errors

✓ Project runs

✓ Output matches expected report

---

# Final Rule

Prioritize maintainability over cleverness.

When uncertain, preserve the existing architecture and extend it rather than redesigning it.

# Source of Truth Priority

When the same information exists in multiple places, use the following priority.

Priority 1 (Highest)

config/business_rules.py

Contains all configurable business values.

Examples

- MAX_PAYOUT
- FD_INCENTIVE_AMOUNT
- FD_INCENTIVE_THRESHOLD
- CLAWBACK_PERCENTAGE
- CONNECTOR_PERCENTAGE

-----------------------------------

Priority 2

config/schema.py

Canonical column names.

-----------------------------------

Priority 3

config/column_aliases.py

Maps monthly Excel columns to the canonical schema.

-----------------------------------

Priority 4

Documentation in docs/

Used for explanation only.

Documentation must never override code.

-----------------------------------

Priority 5

Comments

Comments are informational only.

Never derive business logic from comments.

# Current Business Constants

MAX_PAYOUT = 80000

CONNECTOR_PERCENTAGE = 0.60

CLAWBACK_PERCENTAGE = 0.20

FD_INCENTIVE_THRESHOLD = 3

FD_INCENTIVE_AMOUNT = 1500

These values must always be read from

config/business_rules.py

Never hardcode them inside services.