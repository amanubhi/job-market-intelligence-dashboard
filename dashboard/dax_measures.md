# Suggested DAX Measures

Use these if you want to recreate KPI cards and ranking logic inside Power BI instead of relying only on the exported CSVs.

```DAX
Total Analyst Postings = SUM('summary_kpis'[value])
```

For a cleaner model, many users prefer converting `summary_kpis` into separate measures after import:

```DAX
Total Analyst Postings =
CALCULATE(
    MAX('summary_kpis'[value]),
    'summary_kpis'[metric] = "total_analyst_postings"
)

Postings With Salary =
CALCULATE(
    MAX('summary_kpis'[value]),
    'summary_kpis'[metric] = "postings_with_salary"
)

Distinct Skills =
CALCULATE(
    MAX('summary_kpis'[value]),
    'summary_kpis'[metric] = "distinct_skills"
)

Distinct Markets =
CALCULATE(
    MAX('summary_kpis'[value]),
    'summary_kpis'[metric] = "distinct_markets"
)
```
