# Sales RO Payout V2

Version: 2.0

---

# Project Overview

Sales RO Payout V2 is a production-ready FastAPI application that automates the complete Sales Relationship Officer (RO) incentive calculation process.

The application reads multiple Excel workbooks, validates them, transforms the data into a canonical schema, applies company payout policies, calculates incentives, and exports a formatted payout report.

This application replaces manual Excel calculations.

---

# Project Type

ETL Application

Extract

↓

Transform

↓

Calculate

↓

Export

This is NOT a CRUD application.

---

# Objective

Eliminate manual payout calculations.

Support multiple monthly Excel formats.

Generate consistent payout reports.

Reduce human errors.

Improve maintainability.

---

# Input Files

The application accepts the following files.

## 1. RO Master

Contains employee master data.

Examples:

April RO

May RO

Future RO

Contains:

Employee Code

Employee Name

LO User Name

DOJ

DOL

Status

Branch

Region

Role

Business Unit

---

## 2. Disbursement

Contains loan disbursement data.

Contains:

Loan Number

LO

Source

Disbursement Amount

Connector Amount

FD Count

Dashboard may change every month.

Reader must normalize every format.

---

## 3. Policy

Contains payout slabs.

Uses

Total Disbursement

+

MOB Category

↓

Rate

Only one sheet is required.

---

## 4. Collection

Optional.

Determines Bounce.

Bounce

↓

20% Clawback

---

## 5. Reference Date

Selected by the user.

Used for MOB calculation.

---

# Output

Generate one Excel report.

Columns

Code

Name

Status

DOJ

DOL

Branch

Region

LO User name

Disbursement Self

Disbursement amount (Connector)

Total Disb

Connector of the Total 60%

Incentive Disbursement

MOB

MOB Category

Disb Incentive

Total FD

FD Incentive

Total Incentive

1st Time Bounce

Clawback 20%

Grand Incentive Total -Capped Rs-80000/-

Output must match the existing company report.

---

# High Level Flow

Upload Files

↓

Validate

↓

Read Excel

↓

Normalize Columns

↓

Merge Data

↓

Calculate MOB

↓

Lookup Policy

↓

Calculate Incentive

↓

Apply FD

↓

Apply Bounce

↓

Apply Cap

↓

Export Excel

---

# Technology

Python 3.12

FastAPI

Pandas

OpenPyXL

Jinja2

HTML

CSS

JavaScript

---

# Design Goals

Production Ready

Modular

Scalable

Easy to Maintain

Reusable

Testable

No duplicate code

No hardcoded business logic

---

# Project Status

Architecture is frozen.

Development will continue module by module.

Completed modules will not be redesigned unless a bug is found.