# Job Market Intelligence Dashboard

This project analyzes the data analyst job market using Luke Barousse's published `data_jobs` dataset and turns raw job postings into dashboard-ready labor market intelligence.

## Project Goal

Answer four business questions hiring managers care about:

1. What are the highest paying data analyst roles?
2. Which skills appear most frequently?
3. Which skills correlate with higher salaries?
4. Which cities have the most demand?

## Stack

- SQL for analysis
- Python for ingestion and export
- SQLite for the local analytical database
- Power BI or Tableau for visualization

## Source Data

This project uses Luke Barousse's public Hugging Face dataset:

- [lukebarousse/data_jobs](https://huggingface.co/datasets/lukebarousse/data_jobs)

The pipeline downloads the raw CSV, generates a stable row-level `job_id`, loads the file into SQLite as `data_jobs`, and explodes the `job_skills` array into a second table named `data_analyst_skills` for skill-level analysis.

Key raw columns used in this project:

- `job_title_short`
- `job_title`
- `company_name`
- `job_location`
- `job_posted_date`
- `salary_year_avg`
- `job_skills`

## Repository Layout

- [`sql/01_highest_paying_roles.sql`](/Users/amanjotubhi/Documents/Data Analyst Project/sql/01_highest_paying_roles.sql)
- [`sql/02_most_frequent_skills.sql`](/Users/amanjotubhi/Documents/Data Analyst Project/sql/02_most_frequent_skills.sql)
- [`sql/03_skills_salary_correlation.sql`](/Users/amanjotubhi/Documents/Data Analyst Project/sql/03_skills_salary_correlation.sql)
- [`sql/04_top_cities_demand.sql`](/Users/amanjotubhi/Documents/Data Analyst Project/sql/04_top_cities_demand.sql)
- [`sql/05_dashboard_views.sql`](/Users/amanjotubhi/Documents/Data Analyst Project/sql/05_dashboard_views.sql)
- [`python/download_dataset.py`](/Users/amanjotubhi/Documents/Data Analyst Project/python/download_dataset.py)
- [`python/build_sqlite_db.py`](/Users/amanjotubhi/Documents/Data Analyst Project/python/build_sqlite_db.py)
- [`python/export_dashboard_data.py`](/Users/amanjotubhi/Documents/Data Analyst Project/python/export_dashboard_data.py)
- [`dashboard/power_bi_build_guide.md`](/Users/amanjotubhi/Documents/Data Analyst Project/dashboard/power_bi_build_guide.md)
- [`dashboard/tableau_build_guide.md`](/Users/amanjotubhi/Documents/Data Analyst Project/dashboard/tableau_build_guide.md)
- [`dashboard/dax_measures.md`](/Users/amanjotubhi/Documents/Data Analyst Project/dashboard/dax_measures.md)

## Executive Summary

This project turns raw labor market data into a dashboard for answering three practical career questions:

- Which analyst roles pay the most?
- Which skills are baseline expectations versus premium differentiators?
- Which markets concentrate the most hiring demand?

## How To Run

### 1. Download the raw dataset

```bash
python3 python/download_dataset.py --out data/raw/data_jobs.csv
```

### 2. Build the SQLite database

```bash
python3 python/build_sqlite_db.py --csv data/raw/data_jobs.csv --db data/raw/jobs.db
```

This creates:

- `data_jobs`
- `data_analyst_skills`

### 3. Export dashboard tables

```bash
python3 python/export_dashboard_data.py --db data/raw/jobs.db --out data/processed
```

This produces:

- `top_paying_roles.csv`
- `top_skills_frequency.csv`
- `top_skills_salary.csv`
- `top_cities_demand.csv`
- `summary_kpis.csv`

### 4. Build the dashboard in Power BI or Tableau

Use the CSV outputs from `data/processed/` and follow [`dashboard/power_bi_build_guide.md`](/Users/amanjotubhi/Documents/Data Analyst Project/dashboard/power_bi_build_guide.md).

For Tableau, use [`dashboard/tableau_build_guide.md`](/Users/amanjotubhi/Documents/Data Analyst Project/dashboard/tableau_build_guide.md).

## SQL Logic

The analysis is done directly against the raw jobs table and the derived analyst skills table:

- Top-paying roles come from `data_jobs`
- Skill frequency comes from `data_analyst_skills`
- Skill salary correlation comes from `data_analyst_skills` filtered to rows with salary
- City demand comes from `data_jobs`

## Insight Story

This project is built to support a clear market narrative:

- Compensation: identify which analyst roles and employers sit at the top of the salary market.
- Skills demand: separate baseline skills from differentiating skills.
- Skills premium: show which tools are associated with higher salaries, not just higher posting volume.
- Geography: identify where hiring concentration is strongest and where compensation/demand diverge.

## How To Talk Through The Findings

When presenting this project, anchor the story in business tradeoffs instead of just charts:

- High frequency skills show the floor for employability.
- High salary skills show the ceiling for specialization.
- City demand shows where opportunity volume is concentrated.
- Top-paying roles show how employers package analytics work at the premium end of the market.

## Key Insights

- The dataset contains 785,741 total job postings, including 196,075 postings tagged as `Data Analyst`. Only 5,451 analyst postings include salary data, so salary findings are directionally useful but based on a narrower subset.
- The highest-paying analyst titles, using roles with at least 5 salary-tagged postings, were `Staff Data Analyst` ($164.9K average), `Data Analyst, Marketing` ($153.2K), and `Principal Data Analyst` ($150.4K).
- The most requested analyst skills were SQL (92,428 postings, 47.14%), Excel (66,860, 34.10%), Python (57,190, 29.17%), Tableau (46,455, 23.69%), and Power BI (39,380, 20.08%). This is the baseline analyst toolkit in the market.
- Among skills with at least 50 salary-tagged postings, the strongest salary premiums appeared in Airflow ($116.8K average), Scala ($115.5K), Linux ($114.9K), Confluence ($114.7K), and Git ($114.2K). The pattern suggests higher pay for analysts with stronger engineering or platform-adjacent skills.
- The largest hiring markets were Remote (13,326 postings), Singapore (6,573), Paris (3,786), New York (3,037), and Atlanta (2,741). Because the source mixes cities, countries, and remote labels in `job_location`, this should be interpreted as top hiring markets rather than strictly standardized cities.

## Resume-Ready Takeaway

This project demonstrates that I can:

- build a repeatable data pipeline from a public source
- transform semi-structured fields into analysis-ready tables
- answer business questions with SQL instead of only exploratory notebooks
- package findings into dashboard-ready outputs for stakeholder consumption

## Data Caveats

- `job_location` is not fully standardized, so some records are cities while others are countries or remote labels.
- Salary analysis depends on explicit salary fields and therefore covers a much smaller share of postings than demand analysis.

## Interview Talking Point

The strongest insight is that the most common analyst skills are not the same as the highest-paying ones. SQL, Excel, and Tableau dominate demand, but higher salaries tend to cluster around analysts who can work closer to data engineering and platform tooling.
