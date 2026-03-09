# Wisconsin Police & Fire Collective Bargaining Agreements Database

A SQLite database documenting the collective bargaining agreements (CBAs) between
Wisconsin's ten largest municipalities and their police and fire departments.

## Municipalities Covered

| Rank | Municipality | County | Pop. (approx.) |
|------|-------------|--------|----------------|
| 1 | Milwaukee | Milwaukee | 577,000 |
| 2 | Madison | Dane | 269,000 |
| 3 | Green Bay | Brown | 110,000 |
| 4 | Kenosha | Kenosha | 100,000 |
| 5 | Racine | Racine | 78,000 |
| 6 | Appleton | Outagamie | 77,000 |
| 7 | Waukesha | Waukesha | 72,000 |
| 8 | Eau Claire | Eau Claire | 69,000 |
| 9 | Oshkosh | Winnebago | 66,000 |
| 10 | Janesville | Rock | 66,000 |

## Files

| File | Description |
|------|-------------|
| `wi_labor_agreements.db` | SQLite database (primary source) |
| `create_db.py` | Script that creates and populates the database |
| `export_csv.py` | Exports the database to CSV files in `csv_exports/` |
| `csv_exports/agreements_overview.csv` | One row per CBA: parties, dates, status, document URL |
| `csv_exports/wage_details.csv` | Salary ranges, hourly rates, wage increase percentages |
| `csv_exports/benefit_details.csv` | Pension, health insurance, work schedules, grievance rights |

## Database Schema

```
municipalities      agreements          wage_provisions     benefit_provisions
──────────────      ──────────────────  ───────────────     ──────────────────
id (PK)         ←── municipality_id     agreement_id (FK)   agreement_id (FK)
name                department          starting_salary      pension_system
population          union_name          max_salary           employee_pension_pct
county              union_local         hourly_rate_start    employer_pension_pct
website             union_affiliation   hourly_rate_max      health_insurance_plans
                    contract_start_year cumulative_pct       work_schedule
                    contract_end_year   increase_notes       grievance_rights
                    contract_status     wage_notes           notable_provisions
                    document_url
                    source_notes
```

## Legal Context

**Act 10 (2011):** Wisconsin's Act 10 stripped most public employees of broad
collective bargaining rights but **exempted police and fire unions**, who retained
full bargaining over wages, hours, and conditions of employment.

**December 2024:** A Dane County Circuit Court ruling found Act 10's two-tier
structure unconstitutional (stayed pending Wisconsin Supreme Court review).

**2023 Wisconsin Act 34:** Clarified that health insurance is a mandatory subject
of bargaining — a direct result of the Racine labor dispute.

**Wisconsin Retirement System (WRS):** All municipalities participate in WRS.
Protective occupation employees (police/fire) may retire at age 50.
2025 contribution rates: 6.95% employee; employer varies by tier (total combined
rate ~14.30% with Social Security; ~19.10% without).

## Common CBA Provisions

| Topic | Typical Terms |
|-------|--------------|
| Pension | WRS; vesting and early retirement at age 50 for protective category |
| Police shifts | 8-hour or 10-hour rotating shifts |
| Fire shifts | 24-on / 48-off; three-platoon system |
| Grievance/discipline | Varies: Green Bay, Kenosha, Madison, Racine **bar** discipline grievances; Milwaukee and Waukesha **allow** them |
| Health insurance | City group plans; HDHP increasingly common; disputed in Racine |

## Quick-Start Queries

```sql
-- All agreements with key dates
SELECT m.name, a.department, a.union_name,
       a.contract_start_year || '–' || a.contract_end_year AS term,
       a.contract_status
FROM agreements a
JOIN municipalities m ON m.id = a.municipality_id
ORDER BY m.name, a.department;

-- Starting salaries where known
SELECT m.name, a.department, w.starting_salary_annual, w.hourly_rate_start
FROM wage_provisions w
JOIN agreements a ON a.id = w.agreement_id
JOIN municipalities m ON m.id = a.municipality_id
WHERE w.starting_salary_annual IS NOT NULL
ORDER BY w.starting_salary_annual DESC;

-- Grievance rights by city
SELECT m.name, a.department, b.grievance_rights
FROM benefit_provisions b
JOIN agreements a ON a.id = b.agreement_id
JOIN municipalities m ON m.id = a.municipality_id
ORDER BY m.name, a.department;
```

## Usage

```bash
# Recreate the database
python3 wi_labor_agreements/create_db.py

# Export to CSV
python3 wi_labor_agreements/export_csv.py

# Query directly
sqlite3 wi_labor_agreements/wi_labor_agreements.db
```

## Data Sources & Notes

Contracts were researched from publicly available city websites, WERC filings,
local news outlets, and union websites as of **March 2026**. Where contract
documents are not publicly posted online, an open records request under the
Wisconsin Open Records Law to the respective city's Human Resources or City
Clerk's office is the recommended path.

Key sources:
- [City of Milwaukee Labor Contracts](https://city.milwaukee.gov/DER/PoliciesProcedures/LaborContracts)
- [City of Madison Labor Contracts](https://www.cityofmadison.com/human-resources/labor-contracts)
- [City of Green Bay Contracts & Wage Schedules](https://www.greenbaywi.gov/207/Contracts-Wage-Schedules)
- [City of Kenosha (KPPA)](https://www.kenosha.org/KPPA%202023-2025%20Labor%20Agreement.pdf)
- [City of Kenosha (IAFF Local 414)](https://www.kenosha.org/L414%202023-2025%20Labor%20Agreement.pdf)
- [City of Racine HR](https://www.cityofracinehr.org)
- [City of Appleton Collective Bargaining](https://www.appleton.org/government/human-resources/colllective-bargaining)
- [City of Oshkosh Labor Agreements](https://www.oshkoshwi.gov/HumanResources/LaborAgreementsPaySchedules.aspx)
- [Wisconsin Employment Relations Commission (WERC)](https://werc.wi.gov)
- [Professional Fire Fighters of Wisconsin](https://www.pffw.org)
