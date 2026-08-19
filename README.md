#  E-Commerce ETL & Data Warehouse Pipeline

A complete End-to-End ETL and Data Warehouse project built with Python and Pandas using the Online Retail dataset.

The project demonstrates how raw e-commerce transaction data can be extracted, cleaned, transformed, validated, modeled using a Star Schema, and loaded into a Data Warehouse.

It also includes pipeline orchestration, retry mechanisms, failure handling, scheduling, and data quality validation.

---

##  Project Overview

The pipeline processes the Online Retail Dataset containing more than 541K raw transactions.

The complete workflow is:

```text
                Raw Excel Data
                      │
                      ▼
                  EXTRACT
                      │
                      ▼
                 TRANSFORM
                      │
              ┌───────┴────────┐
              │ Data Cleaning  │
              │ Data Quality   │
              │ Business Rules │
              └───────┬────────┘
                      │
                      ▼
              Dimension Lookups
                      │
                      ▼
                FACT SALES
                      │
                      ▼
              Data Warehouse
                      │
                      ▼
             Pipeline Orchestration
                      │
                      ▼
               Scheduling
