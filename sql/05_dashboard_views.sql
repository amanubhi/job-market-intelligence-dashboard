CREATE VIEW IF NOT EXISTS vw_top_paying_roles AS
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
ORDER BY avg_salary_year DESC, salary_postings DESC;

CREATE VIEW IF NOT EXISTS vw_top_skills_frequency AS
SELECT
    skill,
    COUNT(DISTINCT job_id) AS posting_count,
    ROUND(
        100.0 * COUNT(DISTINCT job_id) / (
            SELECT COUNT(*)
            FROM data_jobs
            WHERE job_title_short = 'Data Analyst'
        ),
        2
    ) AS pct_of_analyst_postings
FROM data_analyst_skills
GROUP BY skill
ORDER BY posting_count DESC, skill ASC;

CREATE VIEW IF NOT EXISTS vw_top_skills_salary AS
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
ORDER BY avg_salary_year DESC, postings_with_salary DESC, skill ASC;

CREATE VIEW IF NOT EXISTS vw_top_cities_demand AS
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
ORDER BY posting_count DESC, avg_salary_year DESC, city_market ASC;
