# Sales RO Payout V2

# Column Mapping

Version: 2.0

---

# Purpose

This document maps every supported source column to the canonical schema.

Readers must never hardcode month-specific column names.

Readers should always use config/column_aliases.py.

---

# RO MASTER

## Employee Code

| April | May | Canonical |
|--------|-----|-----------|
| CODE | Code | Code |

---

## Employee Name

| April | May | Canonical |
|--------|-----|-----------|
| Name | Name | Name |

---

## LO User

| April | May | Canonical |
|--------|-----|-----------|
| PHP ID | LO User name | LO_User_Name |

---

## Date Of Joining

| April | May | Canonical |
|--------|-----|-----------|
| DOJ | DOJ | DOJ |

---

## Date Of Leaving

| April | May | Canonical |
|--------|-----|-----------|
| DOL | DOL | DOL |

---

## Status

| April | May | Canonical |
|--------|-----|-----------|
| Status | Status | Status |

---

## Branch

| April | May | Canonical |
|--------|-----|-----------|
| Branch | Branch | Branch |

---

## Area

| April | May | Canonical |
|--------|-----|-----------|
| Area | - | Area |

---

## Region

| April | May | Canonical |
|--------|-----|-----------|
| Region | Region | Region |

---

## Zone

| April | May | Canonical |
|--------|-----|-----------|
| Zone | Zone | Zone |

---

## Hub

| April | May | Canonical |
|--------|-----|-----------|
| Hub | Hub | Hub |

---

## Department

| April | May | Canonical |
|--------|-----|-----------|
| Department | Department | Department |

---

## Business Unit

| April | May | Canonical |
|--------|-----|-----------|
| Business Unit | Business Unit | Business_Unit |

---

# DISBURSEMENT

## LO

| April | May | Canonical |
|--------|-----|-----------|
| LO | LO | LO |

Later parsed into

LO_Code

LO_Name

LO_Normalized

---

## Self Disbursement

| April | May | Canonical |
|--------|-----|-----------|
| Total Disb | Total Disb lka | Total_Disbursement |

---

## Source

| April | May | Canonical |
|--------|-----|-----------|
| Source | Source | Source |

---

## Sub Source

| April | May | Canonical |
|--------|-----|-----------|
| Sub Source | Sub Source | Sub_Source |

---

## FD

| April | May | Canonical |
|--------|-----|-----------|
| FD | Total FD | FD_Count |

---

# POLICY

## Slab

| Source | Canonical |
|----------|-----------|
| 0-15 | From / To |
| 15-20 | From / To |
| 20+ | From / To |

---

## Less than 3 MOB

| Source | Canonical |
|----------|-----------|
| <3 MOB | Rate_LT3 |

---

## Greater than 3 MOB

| Source | Canonical |
|----------|-----------|
| >3 MOB | Rate_GT3 |

---

# COLLECTION

## Employee

| April | May | Canonical |
|--------|-----|-----------|
| LO | LO_Code / LO_Name |

---

## Bounce

| April | May | Canonical |
|--------|-----|-----------|
| Remark | Collection_Flag |

---

# Parsing Rules

## LO Parsing

Input

12345_MAYANK JAIN

↓

LO_Code = 12345

↓

LO_Name = MAYANK JAIN

↓

LO_Normalized = mayankjain

---

# Normalization Rules

Convert to lowercase

Trim spaces

Remove

Space

Underscore

Hyphen

Dot

Example

MAYANK_JAIN

↓

mayankjain

---

# Future Formats

When a new monthly format is received

Update

config/column_aliases.py

Do NOT modify

Services

Exporter

Business Rules

Canonical Schema

These must remain unchanged.