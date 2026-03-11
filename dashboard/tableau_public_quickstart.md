# Tableau Public Quickstart

## Goal

Build and publish the dashboard in about 15 minutes using the CSVs in `data/processed/`.

## Files To Import

- [`data/processed/summary_kpis.csv`](/Users/amanjotubhi/Documents/Data Analyst Project/data/processed/summary_kpis.csv)
- [`data/processed/top_paying_roles.csv`](/Users/amanjotubhi/Documents/Data Analyst Project/data/processed/top_paying_roles.csv)
- [`data/processed/top_skills_frequency.csv`](/Users/amanjotubhi/Documents/Data Analyst Project/data/processed/top_skills_frequency.csv)
- [`data/processed/top_skills_salary.csv`](/Users/amanjotubhi/Documents/Data Analyst Project/data/processed/top_skills_salary.csv)
- [`data/processed/top_cities_demand.csv`](/Users/amanjotubhi/Documents/Data Analyst Project/data/processed/top_cities_demand.csv)

## Dashboard Layout

Use a 1400 x 900 dashboard and arrange the visuals in this order:

1. Top row: four KPI tiles
2. Left middle: highest paying roles bar chart
3. Right middle: top hiring markets bar chart
4. Bottom left: most requested skills bar chart
5. Bottom right: skill demand vs salary premium scatter plot

## Build Steps

### 1. Create KPI Sheets

Create four small sheets from `summary_kpis.csv`, each filtered to one metric:

- `total_analyst_postings`
- `postings_with_salary`
- `distinct_skills`
- `distinct_markets`

Show only the `value` field as large text.

### 2. Highest Paying Roles

From `top_paying_roles.csv`:

- Put `job_title` on Rows
- Put `avg_salary_year` on Columns
- Sort descending
- Show `salary_postings` and `max_salary_year` in the tooltip
- Format the axis as currency

### 3. Top Hiring Markets

From `top_cities_demand.csv`:

- Put `city_market` on Rows
- Put `posting_count` on Columns
- Sort descending
- Show `avg_salary_year` in the tooltip

Use a horizontal bar chart instead of a map. It is more reliable because `job_location` mixes cities, countries, and remote labels.

### 4. Most Requested Skills

From `top_skills_frequency.csv`:

- Put `skill` on Rows
- Put `posting_count` on Columns
- Sort descending
- Show `pct_of_analyst_postings` in the tooltip

### 5. Skill Demand vs Salary Premium

From `top_skills_salary.csv`:

- Put `postings_with_salary` on Columns
- Put `avg_salary_year` on Rows
- Put `skill` on Detail
- Put `postings_with_salary` on Size
- Show `min_salary_year` and `max_salary_year` in the tooltip

## Titles To Use

- `Data Analyst Job Market Intelligence`
- `Highest Paying Analyst Roles`
- `Top Hiring Markets`
- `Most Requested Skills`
- `Skill Demand vs Salary Premium`

## Caption For Tableau Public

Use this as the project description when publishing:

This dashboard analyzes 196K+ data analyst job postings from Luke Barousse's `data_jobs` dataset. It highlights the highest-paying analyst roles, the most requested skills, the skills tied to higher salaries, and the markets with the strongest hiring demand.

## Portfolio Tip

When sharing this project, lead with this point:

The most common analyst skills are not the highest-paying ones. Baseline tools like SQL and Excel dominate demand, while higher salaries tend to cluster around analysts who can work closer to engineering and platform tooling.
