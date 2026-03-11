#!/usr/bin/env python3

import argparse
import csv
import sqlite3
import sys
from pathlib import Path


QUERY_MAP = {
    "top_paying_roles.csv": """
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
    """,
    "top_skills_frequency.csv": """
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
    """,
    "top_skills_salary.csv": """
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
    """,
    "top_cities_demand.csv": """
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
    """,
    "summary_kpis.csv": """
        SELECT 'total_analyst_postings' AS metric, COUNT(*) AS value
        FROM data_jobs
        WHERE job_title_short = 'Data Analyst'
        UNION ALL
        SELECT 'postings_with_salary' AS metric, COUNT(*) AS value
        FROM data_jobs
        WHERE job_title_short = 'Data Analyst'
          AND salary_year_avg IS NOT NULL
        UNION ALL
        SELECT 'distinct_skills' AS metric, COUNT(DISTINCT skill) AS value
        FROM data_analyst_skills
        UNION ALL
        SELECT 'distinct_markets' AS metric, COUNT(DISTINCT job_location) AS value
        FROM data_jobs
        WHERE job_title_short = 'Data Analyst';
    """,
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Export dashboard-ready CSVs from a jobs SQLite database."
    )
    parser.add_argument("--db", required=True, help="Path to SQLite database file.")
    parser.add_argument(
        "--out",
        required=True,
        help="Directory where CSV outputs will be written.",
    )
    return parser.parse_args()


def export_query(cursor: sqlite3.Cursor, query: str, destination: Path) -> None:
    rows = cursor.execute(query)
    headers = [column[0] for column in rows.description]

    with destination.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(headers)
        writer.writerows(rows.fetchall())


def main() -> int:
    args = parse_args()
    db_path = Path(args.db)
    out_dir = Path(args.out)

    if not db_path.exists():
        print(f"Database not found: {db_path}", file=sys.stderr)
        return 1

    out_dir.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(db_path)
    try:
        cursor = connection.cursor()
        for filename, query in QUERY_MAP.items():
            export_query(cursor, query, out_dir / filename)
            print(f"Wrote {out_dir / filename}")
    finally:
        connection.close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
