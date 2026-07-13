# Sales RO Payout V2

# File Formats

Version: 2.0

---

# Purpose

This document describes every supported input file format.

The application should support these formats without changing business logic.

Only Readers should be modified if file formats change.

---

# Supported Files

| File | Required | Purpose |
|-------|----------|---------|
| RO Master | Yes | Employee master |
| Disbursement | Yes | Loan disbursement |
| Policy | Yes | Incentive slab |
| Collection | Optional | Bounce / Clawback |

---

# 1. RO Master

## Supported Versions

✓ April

✓ May

Future versions should be supported by updating:

config/column_aliases.py

---

## Required Columns

Code

Name

DOJ

---

## Optional Columns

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

Business Unit

Cost Center

RO MRM

LO User Name

---

## Monthly Differences

### April

PHP ID

↓

LO_User_Name

---

### May

LO User name

↓

LO_User_Name

---

### Canonical Schema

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

---

# 2. Disbursement

## Supported Versions

✓ April Dashboard

✓ May Dashboard

---

## Important Columns

LO

Source

Sub Source

Total Disb

Total Disb lka

FD

Zone

Region

Hub

---

## LO Format

Example

12345_MAYANK JAIN

↓

LO_Code

12345

↓

LO_Name

MAYANK JAIN

↓

LO_Normalized

mayankjain

---

## Amount Formats

April

Total Disb

Already in Rupees

---

May

Total Disb lka

Values in Lakhs

Convert

×

100000

↓

Rupees

---

## Canonical Schema

LO_Code

LO_Name

LO_Normalized

Source

Sub_Source

Self_Disbursement

Connector_Disbursement

Total_Disbursement

FD_Count

---

# 3. Policy

## Supported Version

Sales RO Policy

---

## Expected Sheet

RO

If not found

↓

Search for

Policy

Slab

Rate

---

## Canonical Schema

From

To

Rate_LT3

Rate_GT3

---

## Example

| From | To | <3 MOB | >3 MOB |
|-------|----|---------|---------|
| 0 | 15 | 0.002 | 0.003 |

---

# 4. Collection

## Supported Versions

April

May

---

## Required Information

Employee

Bounce

---

## Canonical Schema

LO_Code

LO_Name

Collection_Flag

---

## Rules

Employee appears

↓

Collection_Flag = Yes

Employee absent

↓

Collection_Flag = No

---

# File Validation

Each Reader must validate

✓ File Exists

✓ Correct Extension

✓ Required Sheet

✓ Required Columns

✓ Non-empty Workbook

---

# Error Handling

Missing Sheet

↓

ValidationError

Missing Column

↓

ValidationError

Unreadable Workbook

↓

ValidationError

Empty Workbook

↓

ValidationError

---

# Future Monthly Files

When a new monthly format is introduced

DO NOT modify Services.

Update only

config/column_aliases.py

or

the specific Reader responsible for that file.

The canonical schema must remain unchanged.