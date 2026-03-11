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
ORDER BY posting_count DESC, skill ASC
LIMIT 25;
