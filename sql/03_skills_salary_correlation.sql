SELECT
    skill,
    COUNT(DISTINCT job_id) AS postings_with_salary,
    ROUND(AVG(salary_year_avg), 0) AS avg_salary_year,
    ROUND(MIN(salary_year_avg), 0) AS min_salary_year,
    ROUND(MAX(salary_year_avg), 0) AS max_salary_year
FROM data_analyst_skills
WHERE salary_year_avg IS NOT NULL
GROUP BY skill
HAVING COUNT(DISTINCT job_id) >= 10
ORDER BY avg_salary_year DESC, postings_with_salary DESC, skill ASC
LIMIT 25;
