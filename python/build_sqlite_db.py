#!/usr/bin/env python3

import argparse
import ast
import csv
import sqlite3
import sys
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build a SQLite database from Luke Barousse's data_jobs CSV."
    )
    parser.add_argument("--csv", required=True, help="Path to the source CSV file.")
    parser.add_argument("--db", required=True, help="Path to the SQLite database file.")
    return parser.parse_args()


def normalize_value(value: str) -> str | None:
    if value is None:
        return None
    cleaned = value.strip()
    if cleaned == "":
        return None
    return cleaned


def parse_skills(raw_value: str | None) -> list[str]:
    if raw_value is None:
        return []

    cleaned = raw_value.strip()
    if not cleaned or cleaned.lower() == "nan":
        return []

    try:
        parsed = ast.literal_eval(cleaned)
    except (SyntaxError, ValueError):
        return []

    if not isinstance(parsed, list):
        return []

    return [str(item).strip() for item in parsed if str(item).strip()]


def create_tables(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        DROP TABLE IF EXISTS data_jobs;
        DROP TABLE IF EXISTS data_analyst_skills;

        CREATE TABLE data_jobs (
            job_id INTEGER PRIMARY KEY,
            job_title_short TEXT,
            job_title TEXT,
            job_location TEXT,
            job_via TEXT,
            job_schedule_type TEXT,
            job_work_from_home TEXT,
            search_location TEXT,
            job_posted_date TEXT,
            job_no_degree_mention TEXT,
            job_health_insurance TEXT,
            job_country TEXT,
            salary_rate TEXT,
            salary_year_avg REAL,
            salary_hour_avg REAL,
            company_name TEXT,
            job_skills TEXT,
            job_type_skills TEXT
        );

        CREATE TABLE data_analyst_skills (
            job_id INTEGER NOT NULL,
            skill TEXT NOT NULL,
            salary_year_avg REAL,
            job_location TEXT,
            company_name TEXT,
            PRIMARY KEY (job_id, skill)
        );

        CREATE INDEX idx_data_jobs_title ON data_jobs(job_title_short);
        CREATE INDEX idx_data_jobs_location ON data_jobs(job_location);
        CREATE INDEX idx_data_jobs_salary ON data_jobs(salary_year_avg);
        CREATE INDEX idx_data_analyst_skills_skill ON data_analyst_skills(skill);
        """
    )


def build_database(csv_path: Path, db_path: Path) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(db_path)
    try:
        create_tables(connection)

        with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)

            job_rows = []
            skill_rows = []

            for index, row in enumerate(reader, start=1):
                job_id_raw = normalize_value(row.get("job_id"))
                job_id = int(float(job_id_raw)) if job_id_raw else index
                salary_year_raw = normalize_value(row.get("salary_year_avg"))
                salary_hour_raw = normalize_value(row.get("salary_hour_avg"))

                salary_year_avg = float(salary_year_raw) if salary_year_raw else None
                salary_hour_avg = float(salary_hour_raw) if salary_hour_raw else None

                job_record = (
                    job_id,
                    normalize_value(row.get("job_title_short")),
                    normalize_value(row.get("job_title")),
                    normalize_value(row.get("job_location")),
                    normalize_value(row.get("job_via")),
                    normalize_value(row.get("job_schedule_type")),
                    normalize_value(row.get("job_work_from_home")),
                    normalize_value(row.get("search_location")),
                    normalize_value(row.get("job_posted_date")),
                    normalize_value(row.get("job_no_degree_mention")),
                    normalize_value(row.get("job_health_insurance")),
                    normalize_value(row.get("job_country")),
                    normalize_value(row.get("salary_rate")),
                    salary_year_avg,
                    salary_hour_avg,
                    normalize_value(row.get("company_name")),
                    normalize_value(row.get("job_skills")),
                    normalize_value(row.get("job_type_skills")),
                )
                job_rows.append(job_record)

                if normalize_value(row.get("job_title_short")) != "Data Analyst":
                    continue

                for skill in sorted(set(parse_skills(row.get("job_skills")))):
                    skill_rows.append(
                        (
                            job_id,
                            skill,
                            salary_year_avg,
                            normalize_value(row.get("job_location")),
                            normalize_value(row.get("company_name")),
                        )
                    )

        connection.executemany(
            """
            INSERT INTO data_jobs (
                job_id,
                job_title_short,
                job_title,
                job_location,
                job_via,
                job_schedule_type,
                job_work_from_home,
                search_location,
                job_posted_date,
                job_no_degree_mention,
                job_health_insurance,
                job_country,
                salary_rate,
                salary_year_avg,
                salary_hour_avg,
                company_name,
                job_skills,
                job_type_skills
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
            """,
            job_rows,
        )
        connection.executemany(
            """
            INSERT INTO data_analyst_skills (
                job_id,
                skill,
                salary_year_avg,
                job_location,
                company_name
            ) VALUES (?, ?, ?, ?, ?);
            """,
            skill_rows,
        )
        connection.commit()
    finally:
        connection.close()


def main() -> int:
    args = parse_args()
    csv_path = Path(args.csv)
    db_path = Path(args.db)

    if not csv_path.exists():
        print(f"CSV not found: {csv_path}", file=sys.stderr)
        return 1

    build_database(csv_path, db_path)
    print(f"Built database: {db_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
