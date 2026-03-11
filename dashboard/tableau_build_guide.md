# Tableau Build Guide

## Load Data

Connect Tableau to these files in `data/processed/`:

- `summary_kpis.csv`
- `top_paying_roles.csv`
- `top_skills_frequency.csv`
- `top_skills_salary.csv`
- `top_cities_demand.csv`

Use the files as separate data sources. This project does not require joins unless you want a single workbook source.

## Recommended Dashboard Layout

Build a one-page dashboard with four sections:

1. KPI header
2. Compensation
3. Skills
4. Geography

## Worksheets

### KPI Header

Create four text sheets or KPI BANs:

- Total Analyst Postings
- Postings With Salary
- Distinct Skills
- Distinct Markets

Map each sheet to one filtered row from `summary_kpis.csv`.

### Highest Paying Roles

- Sheet type: horizontal bar chart
- Dimension: `job_title`
- Measure: `avg_salary_year`
- Tooltip: `salary_postings`, `max_salary_year`
- Sort: descending by `avg_salary_year`
- Title: `Highest Paying Data Analyst Roles`

### Most Requested Skills

- Sheet type: horizontal bar chart
- Dimension: `skill`
- Measure: `posting_count`
- Tooltip: `pct_of_analyst_postings`
- Sort: descending by `posting_count`
- Title: `Most Requested Skills`

### Skill Premium

- Sheet type: scatter plot
- Detail: `skill`
- Columns: `postings_with_salary`
- Rows: `avg_salary_year`
- Size: `postings_with_salary`
- Tooltip: `min_salary_year`, `max_salary_year`
- Title: `Skill Demand vs Salary Premium`

### Top Hiring Markets

- Sheet type: symbol map or horizontal bar chart
- Dimension: `city_market`
- Measure: `posting_count`
- Tooltip: `avg_salary_year`
- Title: `Top Hiring Markets`

If Tableau geocoding struggles with mixed city/country labels, use the bar chart instead of the map. That is the safer choice for this dataset.

## Formatting

- Format salary measures as currency with no decimals.
- Format percentages with one or two decimals.
- Keep the KPI row at the top and the scatter plot large enough to show label overlap clearly.

## Story To Present

Use the dashboard to explain:

- SQL, Excel, Python, Tableau, and Power BI define the analyst baseline.
- Engineering-adjacent tools such as Airflow, Scala, and Linux carry a salary premium.
- Hiring demand is concentrated in remote roles and a small number of major markets.

