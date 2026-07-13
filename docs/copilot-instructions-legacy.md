# Sales RO Payout Automation

## Project Overview

Build a web-based application that automates the Sales RO payout calculation process.

Currently the payout is calculated manually using multiple Excel files.

The application should allow the user to upload the required Excel files, perform all calculations automatically, and generate a final payout report in Excel format.

---

# Business Objective

Automate monthly payout calculation for Sales Relationship Officers (RO).

The system should

- Read employee master data
- Read monthly disbursement data
- Read payout policy
- Calculate Months on Book (MOB)
- Apply payout policy
- Generate final payout report

No manual Excel calculations should be required.

---

# Input Files

The application accepts three Excel files.

## 1. RO Master File

Example

```
RO - Mayank.xlsx
```

Purpose

Contains employee master information.

Required Columns

| Column |
|----------|
| Code |
| Name |
| DOJ |

Example

| Code | Name | DOJ |
|------|------|------------|
|10001|Rahul Sharma|15-Apr-2026|

---

## 2. Disbursement File

Example

```
Disb Data - May'26 System.xlsx
```

Sheet Name

```
Main Data
```

Required Columns

| Column |
|----------|
| LO |
| ZONE |
| Total disb lka |

Purpose

Contains all loan disbursement transactions.

Only records where

```
ZONE == HL
```

should be considered.

Example

| LO | Zone | Total disb lka |
|------|------|--------------|
|Rahul Sharma|HL|15|
|Rahul Sharma|HL|25|
|Rahul Sharma|LAP|30|

Result

Only

15 + 25

should be considered.

---

## 3. Policy File

Example

```
Policy - Sales RO.xlsx
```

Purpose

Contains payout slabs.

Example

| From | To | <3 MOB | >3 MOB |
|------|------|---------|---------|
|10|14.99|0.001|NA|
|15|19.99|0.002|0.002|
|20|24.99|0.003|0.003|
|25|34.99|0.0045|0.0045|
|35|49.99|0.006|0.006|
|50|74.99|0.007|0.007|
|75|9999|0.008|0.008|

---

# Business Logic

Reference Date

```
31-May-2026
```

For every employee

Calculate

Months On Book (MOB)

using

```
DOJ
```

If

```
MOB < 3
```

Use

```
<3 MOB
```

column.

Otherwise

Use

```
>3 MOB
```

column.

---

# Calculation Flow

Step 1

Read RO Master

↓

Extract

- Code
- Name
- DOJ

---

Step 2

Read Disbursement

↓

Read

Main Data

↓

Filter

```
ZONE == HL
```

---

Step 3

Group

```
LO
```

↓

Calculate

```
SUM(Total disb lka)
```

---

Step 4

Match

```
LO

↓

Employee Name
```

from RO Master.

---

Step 5

Calculate

Months on Book.

---

Step 6

Determine

```
<3 MOB

or

>3 MOB
```

---

Step 7

Find applicable policy slab.

Example

```
42 Lakh

↓

35-49.99

↓

Rate = 0.006
```

---

Step 8

Calculate

Final Payout.

---

Step 9

Generate Output Excel.

---

# Output

Output File

```
Payout_Report.xlsx
```

Columns

| Column |
|----------|
| Employee Code |
| Employee Name |
| DOJ |
| MOB |
| MOB Category |
| Total HL Disbursement |
| Payout |

No policy columns are required in output.

---

# UI Requirements

Simple upload page.

```
Sales RO Payout Calculator

Upload RO Master

Upload Policy

Upload Disbursement

Reference Date

Generate Report

Download Report
```

---

# Validation

Before calculation verify

RO File

- Required columns exist

Policy File

- Required columns exist

Disbursement File

- Sheet "Main Data" exists

- Required columns exist

If validation fails

Show proper error message.

Do not continue calculation.

---

# Folder Structure

```
sales-ro-payout/

backend/

frontend/

services/

utils/

output/

input/
```

---

# Backend Modules

## ro_reader.py

Responsibilities

- Read RO Master
- Validate columns
- Return DataFrame

---

## disb_reader.py

Responsibilities

- Read Main Data
- Filter HL
- Return DataFrame

---

## policy_reader.py

Responsibilities

- Read Policy
- Validate slabs

---

## payout_engine.py

Responsibilities

- Merge datasets
- Calculate MOB
- Apply policy
- Calculate payout

---

## excel_export.py

Responsibilities

Generate

```
Payout_Report.xlsx
```

---

# Future Improvements

Support automatic month detection.

Example

```
Disb Data - May'26.xlsx

↓

31-May-2026
```

Support drag and drop upload.

Support dashboard.

Support multiple months.

Support audit logs.

Support authentication.

---

# Tech Stack

Backend

- FastAPI

Frontend

- React or Next.js

Excel Processing

- Pandas
- OpenPyXL

Deployment

- Docker
- Windows Server
- Linux

---

# Development Phases

## Phase 1

Project setup

Folder structure

Dependencies

---

## Phase 2

RO Reader

---

## Phase 3

Disbursement Reader

---

## Phase 4

Policy Reader

---

## Phase 5

Validation

---

## Phase 6

Payout Engine

---

## Phase 7

Excel Generator

---

## Phase 8

Upload API

---

## Phase 9

Frontend Upload Page

---

## Phase 10

Testing

Test with multiple months.

Validate output with manual calculations.

Fix edge cases.

---

# Success Criteria

The user uploads three Excel files.

Clicks

```
Generate Report
```

Within a few seconds

The system downloads

```
Payout_Report.xlsx
```

containing the complete payout calculation with zero manual Excel work.