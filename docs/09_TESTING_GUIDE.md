# Sales RO Payout V2

# Testing Guide

Version: 2.0

---

# Purpose

This document defines the testing strategy for the Sales RO Payout V2 application.

Every feature must be tested before it is considered complete.

Testing is mandatory.

---

# Testing Strategy

The application uses three testing levels.

1. Unit Tests

2. Integration Tests

3. Regression Tests

---

# Unit Tests

Every Reader must have unit tests.

Readers

✓ ROReader

✓ DisbursementReader

✓ PolicyReader

✓ CollectionReader

Every Service

✓ MergeService

✓ MOBService

✓ PolicyService

✓ FDService

✓ BounceService

✓ PayoutService

---

# Integration Tests

Integration tests verify the complete processing pipeline.

RO

+

Disbursement

+

Policy

+

Collection

↓

Merge

↓

MOB

↓

Policy

↓

FD

↓

Bounce

↓

Export

↓

Excel

Expected Result

Generated Excel matches company output.

---

# Regression Tests

Regression tests ensure new changes do not break previous functionality.

Reference files

April

May

Future sample files

Every bug fixed must include a regression test.

---

# Test Folder

tests/

Contains

test_ro_reader.py

test_disb_reader.py

test_policy_reader.py

test_collection_reader.py

test_merge_service.py

test_mob_service.py

test_policy_service.py

test_fd_service.py

test_bounce_service.py

test_payout_service.py

test_export.py

---

# Sample Data

Use actual company sample files.

Reference Data

April

May

Policy

Collection

Expected Output

Never create artificial datasets unless necessary.

---

# Reader Tests

Each Reader should verify

✓ File Exists

✓ Correct Sheet

✓ Required Columns

✓ Optional Columns

✓ Canonical Schema

✓ Empty File Handling

✓ Invalid File Handling

---

# Merge Tests

Verify

Merge by Employee Code

↓

Merge by LO User Name

↓

Merge by Normalized Name

↓

Missing Employee Handling

---

# MOB Tests

Verify

Reference Date

DOJ

↓

Completed Months

Examples

DOJ

01-Jan-2024

Reference

01-Apr-2024

Expected

3

Negative MOB

↓

0

---

# Policy Tests

Verify

Correct slab selected

Correct rate

Unknown slab

↓

0

---

# FD Tests

Verify

FD Count

↓

FD Incentive

Threshold

↓

No Incentive

---

# Bounce Tests

Verify

Employee in Collection

↓

Bounce

Employee not found

↓

No Bounce

Verify

20% Clawback

---

# Payout Tests

Verify

Disbursement Incentive

+

FD Incentive

↓

Total Incentive

↓

Bounce

↓

Cap

↓

Final Amount

---

# Export Tests

Verify

Excel created

Correct sheet

Correct column order

Currency formatting

Date formatting

Borders

Header style

Freeze Pane

Auto Width

---

# Error Tests

Verify

Missing RO

Missing Policy

Missing Required Column

Missing Sheet

Unreadable Workbook

Empty Workbook

Application should fail with meaningful ValidationError messages.

---

# Performance Tests

Verify

Large RO file

Large Disbursement file

Large Collection file

Processing time should remain acceptable.

Avoid duplicate DataFrames.

Avoid unnecessary loops.

---

# Manual Testing Checklist

Upload April Files

↓

Verify Output

Upload May Files

↓

Verify Output

Upload Collection

↓

Verify Bounce

Remove Collection

↓

Verify No Bounce

Change Reference Date

↓

Verify MOB

Change Policy

↓

Verify Incentive

---

# Bug Workflow

Reproduce Bug

↓

Create Test

↓

Fix Code

↓

Run Tests

↓

Commit

Never fix a bug without adding a test.

---

# Definition of Done

A module is complete only if

✓ Unit Tests Pass

✓ Integration Tests Pass

✓ Regression Tests Pass

✓ Documentation Updated

✓ Logging Added

✓ No Lint Errors

✓ Output Matches Expected Report

---

# Long-Term Goal

The application should support future monthly files while maintaining compatibility with the verified April and May reference outputs.

Business logic changes must be validated through regression tests before release.