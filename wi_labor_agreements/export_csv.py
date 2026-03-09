#!/usr/bin/env python3
"""
Export the Wisconsin labor agreements database to CSV files.
Produces one CSV per logical view for easy spreadsheet analysis.
"""

import csv
import os
import sqlite3

DB_PATH = os.path.join(os.path.dirname(__file__), "wi_labor_agreements.db")
OUT_DIR  = os.path.join(os.path.dirname(__file__), "csv_exports")

QUERIES = {
    "agreements_overview.csv": """
        SELECT
            m.name                      AS municipality,
            m.population,
            m.county,
            a.department,
            a.union_name,
            a.union_local,
            a.union_affiliation,
            a.contract_start_year,
            a.contract_end_year,
            a.contract_status,
            a.document_url,
            a.source_notes
        FROM agreements a
        JOIN municipalities m ON m.id = a.municipality_id
        ORDER BY m.id, a.department
    """,

    "wage_details.csv": """
        SELECT
            m.name                          AS municipality,
            a.department,
            a.union_name,
            w.starting_salary_annual,
            w.max_salary_annual,
            w.hourly_rate_start,
            w.hourly_rate_max,
            w.cumulative_increase_pct,
            w.annual_increase_notes,
            w.wage_notes
        FROM wage_provisions w
        JOIN agreements a ON a.id = w.agreement_id
        JOIN municipalities m ON m.id = a.municipality_id
        ORDER BY m.id, a.department
    """,

    "benefit_details.csv": """
        SELECT
            m.name                      AS municipality,
            a.department,
            a.union_name,
            b.pension_system,
            b.employee_pension_pct,
            b.employer_pension_pct,
            b.health_insurance_plans,
            b.work_schedule,
            b.grievance_rights,
            b.notable_benefits,
            b.notable_provisions
        FROM benefit_provisions b
        JOIN agreements a ON a.id = b.agreement_id
        JOIN municipalities m ON m.id = a.municipality_id
        ORDER BY m.id, a.department
    """,
}


def export() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    for filename, query in QUERIES.items():
        rows = conn.execute(query).fetchall()
        if not rows:
            continue
        out_path = os.path.join(OUT_DIR, filename)
        with open(out_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows([dict(r) for r in rows])
        print(f"Wrote {len(rows)} rows -> {out_path}")

    conn.close()


if __name__ == "__main__":
    export()
