SELECT
    job_title,
    COUNT(*) AS salary_postings,
    ROUND(AVG(salary_year_avg), 0) AS avg_salary_year,
    ROUND(MAX(salary_year_avg), 0) AS max_salary_year
FROM data_jobs
WHERE job_title_short = 'Data Analyst'
  AND salary_year_avg IS NOT NULL
  AND LOWER(job_title) LIKE '%analyst%'
GROUP BY job_title
HAVING COUNT(*) >= 5
ORDER BY avg_salary_year DESC, salary_postings DESC
LIMIT 25;
