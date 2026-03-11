# Project Summary

## Project

Job Market Intelligence Dashboard

## Goal

Analyze the data analyst job market and turn raw job postings into labor market intelligence.

## Tools

- SQL
- Python
- SQLite
- Power BI or Tableau

## What I Built

- Downloaded Luke Barousse's public `data_jobs` dataset
- Built a repeatable Python pipeline to load the raw CSV into SQLite
- Transformed semi-structured skill data into an analysis-ready table
- Wrote SQL queries to answer compensation, skills, and geography questions
- Exported dashboard-ready CSVs for Power BI and Tableau

## Business Questions Answered

1. What are the highest paying data analyst roles?
2. Which skills appear most frequently?
3. Which skills correlate with higher salaries?
4. Which cities or markets have the most demand?

## Key Results

- The dataset contains 785,741 total job postings and 196,075 postings tagged as Data Analyst.
- Only 5,451 analyst postings include salary data, so salary insights are based on a smaller but useful subset.
- The highest-paying analyst titles were Staff Data Analyst, Data Analyst, Marketing, and Principal Data Analyst.
- The most requested skills were SQL, Excel, Python, Tableau, and Power BI.
- Higher salary signals were associated with engineering-adjacent tools such as Airflow, Scala, Linux, Confluence, and Git.
- The largest hiring markets were Remote, Singapore, Paris, New York, and Atlanta.

## Why This Project Matters

This project shows that I can:

- build a data pipeline from a public source
- model messy real-world data into analysis-ready tables
- answer business questions with SQL
- create stakeholder-facing dashboard outputs

## Files To Review

- [`README.md`](/Users/amanjotubhi/Documents/Data Analyst Project/README.md)
- [`sql/01_highest_paying_roles.sql`](/Users/amanjotubhi/Documents/Data Analyst Project/sql/01_highest_paying_roles.sql)
- [`sql/02_most_frequent_skills.sql`](/Users/amanjotubhi/Documents/Data Analyst Project/sql/02_most_frequent_skills.sql)
- [`sql/03_skills_salary_correlation.sql`](/Users/amanjotubhi/Documents/Data Analyst Project/sql/03_skills_salary_correlation.sql)
- [`sql/04_top_cities_demand.sql`](/Users/amanjotubhi/Documents/Data Analyst Project/sql/04_top_cities_demand.sql)
- [`dashboard/power_bi_build_guide.md`](/Users/amanjotubhi/Documents/Data Analyst Project/dashboard/power_bi_build_guide.md)
- [`dashboard/tableau_build_guide.md`](/Users/amanjotubhi/Documents/Data Analyst Project/dashboard/tableau_build_guide.md)
