# Power BI Build Guide

## Load Data

Import these CSV files from `data/processed/`:

- `top_paying_roles.csv`
- `top_skills_frequency.csv`
- `top_skills_salary.csv`
- `top_cities_demand.csv`
- `summary_kpis.csv`

## Recommended Dashboard Layout

Create a single-page executive dashboard with four zones:

1. KPI row
2. Compensation section
3. Skills section
4. Geography section

## Visuals

### KPI Row

- Card: total analyst postings
- Card: postings with salary
- Card: distinct skills
- Card: distinct markets

### Compensation

- Horizontal bar chart
- Axis: `job_title`
- Values: `avg_salary_year`
- Tooltips: `salary_postings`, `max_salary_year`
- Visual title: `Highest Paying Data Analyst Roles`

### Skills Demand

- Horizontal bar chart
- Axis: `skill`
- Values: `posting_count`
- Tooltip: `pct_of_analyst_postings`
- Visual title: `Most Requested Skills`

### Skills Premium

- Scatter plot
- X-axis: `postings_with_salary`
- Y-axis: `avg_salary_year`
- Details: `skill`
- Size: `postings_with_salary`
- Visual title: `Skill Demand vs Salary Premium`

### Geography

- Filled map or bar chart
- Location: `city_market`
- Values: `posting_count`
- Tooltip: `avg_salary_year`
- Visual title: `Top Hiring Markets`

## Filters

Add slicers for:

- salary threshold band
- city market
- skill

## Dashboard Message

The page should help a recruiter, candidate, or hiring manager answer two questions quickly:

- Where is analyst demand concentrated?
- Which skills move a candidate from common to premium?
