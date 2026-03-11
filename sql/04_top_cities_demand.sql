SELECT
    CASE
        WHEN LOWER(TRIM(job_location)) IN ('anywhere', 'remote') THEN 'Remote'
        ELSE job_location
    END AS city_market,
    COUNT(*) AS posting_count,
    ROUND(AVG(salary_year_avg), 0) AS avg_salary_year
FROM data_jobs
WHERE job_title_short = 'Data Analyst'
GROUP BY city_market
HAVING COUNT(*) >= 5
ORDER BY posting_count DESC, avg_salary_year DESC, city_market ASC
LIMIT 20;
