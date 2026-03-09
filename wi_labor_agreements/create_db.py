#!/usr/bin/env python3
"""
Wisconsin Police & Fire Collective Bargaining Agreements Database
Creates and populates a SQLite database for the ten largest Wisconsin municipalities.
"""

import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "wi_labor_agreements.db")


def create_schema(conn: sqlite3.Connection) -> None:
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS municipalities (
            id          INTEGER PRIMARY KEY,
            name        TEXT NOT NULL,
            population  INTEGER,
            county      TEXT,
            website     TEXT
        );

        CREATE TABLE IF NOT EXISTS agreements (
            id                  INTEGER PRIMARY KEY,
            municipality_id     INTEGER NOT NULL REFERENCES municipalities(id),
            department          TEXT NOT NULL CHECK(department IN ('Police', 'Fire')),
            union_name          TEXT NOT NULL,
            union_local         TEXT,
            union_affiliation   TEXT,
            contract_start_year INTEGER,
            contract_end_year   INTEGER,
            contract_status     TEXT,
            document_url        TEXT,
            source_notes        TEXT
        );

        CREATE TABLE IF NOT EXISTS wage_provisions (
            id                      INTEGER PRIMARY KEY,
            agreement_id            INTEGER NOT NULL REFERENCES agreements(id),
            starting_salary_annual  REAL,
            max_salary_annual       REAL,
            hourly_rate_start       REAL,
            hourly_rate_max         REAL,
            cumulative_increase_pct REAL,
            annual_increase_notes   TEXT,
            wage_notes              TEXT
        );

        CREATE TABLE IF NOT EXISTS benefit_provisions (
            id                      INTEGER PRIMARY KEY,
            agreement_id            INTEGER NOT NULL REFERENCES agreements(id),
            pension_system          TEXT,
            employee_pension_pct    REAL,
            employer_pension_pct    REAL,
            health_insurance_plans  TEXT,
            notable_benefits        TEXT,
            work_schedule           TEXT,
            grievance_rights        TEXT,
            notable_provisions      TEXT
        );
    """)
    conn.commit()


def populate(conn: sqlite3.Connection) -> None:
    # ------------------------------------------------------------------ #
    # MUNICIPALITIES                                                        #
    # ------------------------------------------------------------------ #
    municipalities = [
        # id, name, population (approx.), county, website
        (1,  "Milwaukee",  577000, "Milwaukee", "https://city.milwaukee.gov"),
        (2,  "Madison",    269000, "Dane",       "https://www.cityofmadison.com"),
        (3,  "Green Bay",  110000, "Brown",      "https://www.greenbaywi.gov"),
        (4,  "Kenosha",    100000, "Kenosha",    "https://www.kenosha.org"),
        (5,  "Racine",      78000, "Racine",     "https://www.cityofracine.org"),
        (6,  "Appleton",    77000, "Outagamie",  "https://www.appleton.org"),
        (7,  "Waukesha",    72000, "Waukesha",   "https://www.waukesha-wi.gov"),
        (8,  "Oshkosh",     66000, "Winnebago",  "https://www.oshkoshwi.gov"),
        (9,  "Eau Claire",  69000, "Eau Claire", "https://www.eauclairewi.gov"),
        (10, "Janesville",  66000, "Rock",       "https://www.janesvillewi.gov"),
    ]
    conn.executemany(
        "INSERT OR REPLACE INTO municipalities VALUES (?,?,?,?,?)", municipalities
    )

    # ------------------------------------------------------------------ #
    # AGREEMENTS  (municipality_id, dept, union_name, local, affiliation, #
    #              start_yr, end_yr, status, doc_url, source_notes)        #
    # ------------------------------------------------------------------ #
    agreements = [
        # --- Milwaukee ---
        (1,  1, "Police", "Milwaukee Police Association (MPA)",
             None, "AFL-CIO",
             2023, 2026, "Active – ratified November 2025 (retroactive)",
             "https://city.milwaukee.gov/ImageLibrary/Groups/derAuthors/Policies/2023-2026-MPA_LABOR-AGREEMENT_Final.pdf",
             "City of Milwaukee Labor Contracts page: https://city.milwaukee.gov/DER/PoliciesProcedures/LaborContracts"),

        (2,  1, "Fire", "Milwaukee Professional Firefighters Association",
             "IAFF Local 215", "IAFF / AFL-CIO",
             2023, 2026, "Active",
             "https://city.milwaukee.gov/ImageLibrary/Groups/derAuthors/Policies/Lo-215-2023-2026_LABOR-AGREEMENT.pdf",
             "City of Milwaukee Labor Contracts page: https://city.milwaukee.gov/DER/PoliciesProcedures/LaborContracts"),

        # --- Madison ---
        (3,  2, "Police", "Madison Professional Police Officers Association (MPPOA)",
             None, "Independent",
             2022, 2025, "Active",
             "http://www.mppoa.org/medias/files/current-contract.pdf",
             "Ballotpedia: https://ballotpedia.org/Police_union_collective_bargaining_agreement_for_the_city_of_Madison,_Wisconsin_(2022_-_2025)"),

        (4,  2, "Fire", "Madison Fire Fighters",
             "IAFF Local 311", "IAFF",
             2021, 2025, "Active",
             "https://www.cityofmadison.com/human-resources/documents/contracts/IAFF%20Local%20311%20Contract%202022%20Final.pdf",
             "City of Madison Labor Contracts: https://www.cityofmadison.com/human-resources/labor-contracts"),

        # --- Green Bay ---
        (5,  3, "Police", "Green Bay Professional Police Association",
             None, "Independent",
             None, None, "Active – exact dates not publicly confirmed",
             "https://www.greenbaywi.gov/DocumentCenter/View/306/Police-Officers-Agreement-PDF",
             "City of Green Bay Contracts & Wage Schedules: https://www.greenbaywi.gov/207/Contracts-Wage-Schedules"),

        (6,  3, "Fire", "Green Bay Area Professional Fire Fighters",
             None, "IAFF",
             None, None, "Active – exact dates not publicly confirmed",
             "https://www.greenbaywi.gov/DocumentCenter/View/304/Fire-Fighter-Agreement-PDF",
             "City of Green Bay Contracts & Wage Schedules: https://www.greenbaywi.gov/207/Contracts-Wage-Schedules"),

        # --- Kenosha ---
        (7,  4, "Police", "Kenosha Professional Police Association (KPPA)",
             None, "Independent",
             2023, 2025, "Active; successor 3-year agreement (est. 2026–2028) approved Oct 2025",
             "https://www.kenosha.org/KPPA%202023-2025%20Labor%20Agreement.pdf",
             "Kenosha County Eye: https://kenoshacountyeye.com/2025/10/03/kenosha-police-union-and-city-of-kenosha-reach-new-3-year-contract/"),

        (8,  4, "Fire", "Kenosha Fire Fighters Association",
             "IAFF Local 414", "IAFF / AFL-CIO",
             2023, 2025, "Active",
             "https://www.kenosha.org/L414%202023-2025%20Labor%20Agreement.pdf",
             "Previous agreement: https://www.kenosha.org/images/human-resources/Fire_Fighters_Local_414-IAFF.pdf"),

        # --- Racine ---
        (9,  5, "Police", "Racine Police Association (RPA)",
             None, "Independent",
             2021, 2024, "Fully executed Nov 2025; healthcare/retiree benefits dispute ongoing (Dane County Ct. & WERC)",
             "https://www.cityofracinehr.org/wp-content/uploads/2025/11/RPA-CBA-2021-2024-Final-Fully-Executed.pdf",
             "Journal Times coverage: https://journaltimes.com/news/local/government-politics/police-union-city-raince-dispute-continues/article_02e2921e-e575-11ef-b042-23e059f50dea.html"),

        (10, 5, "Fire", "Racine Professional Firefighters",
             "IAFF Local 321", "IAFF / AFL-CIO",
             None, None, "Operating under pre-2021 framework; same healthcare dispute as RPA",
             None,
             "Local 321 website: https://www.racinefirefighters.org/; Fire Rescue 1 coverage re dispute: https://www.firerescue1.com/labor-issues/articles/wis-ffs-to-take-city-to-court-over-cuts-to-healthcare-retiree-benefits-jcW3CG9I2uwl4mqE/"),

        # --- Appleton ---
        (11, 6, "Police", "Appleton Police Protective Association (APPA)",
             None, "Independent",
             2024, 2026, "Active",
             None,
             "City of Appleton Collective Bargaining page: https://www.appleton.org/government/human-resources/colllective-bargaining"),

        (12, 6, "Fire", "Appleton Firefighters",
             None, "IAFF",
             2023, 2025, "Active",
             None,
             "City of Appleton Collective Bargaining page: https://www.appleton.org/government/human-resources/colllective-bargaining"),

        # --- Waukesha ---
        (13, 7, "Police", "Waukesha Professional Police Association",
             None, "WPPA affiliate",
             None, None, "Active – exact dates not publicly confirmed",
             None,
             "City of Waukesha HR: https://www.waukesha-wi.gov/government/public_records/index.php"),

        (14, 7, "Fire", "Waukesha Professional Firefighters",
             "IAFF Local 407", "IAFF",
             2022, 2024, "Active (successor status unknown)",
             None,
             "Waukesha Fire Recruitment: https://www.waukesha-wi.gov/government/departments/fd-recruitment.php; Local 407: http://www.iaff407.org/"),

        # --- Oshkosh ---
        (15, 8, "Police", "Oshkosh Professional Police Association (OPPA)",
             None, "WPPA affiliate",
             2024, 2026, "Active",
             "https://www.oshkoshwi.gov/HumanResources/OPPA-2024-2026.pdf",
             "City of Oshkosh Labor Agreements: https://www.oshkoshwi.gov/HumanResources/LaborAgreementsPaySchedules.aspx"),

        (16, 8, "Fire", "Oshkosh Firefighters",
             "IAFF Local 316", "IAFF",
             2024, 2026, "Active",
             "https://www.oshkoshwi.gov/HumanResources/Local_316_IAFF_2024-2026.pdf",
             "City of Oshkosh Labor Agreements: https://www.oshkoshwi.gov/HumanResources/LaborAgreementsPaySchedules.aspx"),

        # --- Eau Claire ---
        (17, 9, "Police", "Eau Claire Professional Police Association, Local 9",
             "Local 9", "WPPA affiliate",
             2022, 2024, "Active (successor agreement in negotiation as of mid-2024)",
             None,
             "Leader-Telegram: https://www.leadertelegram.com/news/eau-claire-and-the-police-union-are-negotiating-a-new-contract-how-does-that-work/article_6e85b970-66fd-11ef-937e-cb1b47cc5b2d.html"),

        (18, 9, "Fire", "Eau Claire Firefighters",
             "IAFF Local 487", "IAFF",
             2022, 2024, "Active (successor agreement in negotiation as of mid-2024)",
             None,
             "City of Eau Claire: https://www.eauclairewi.gov"),

        # --- Janesville ---
        (19, 10, "Police", "Janesville Professional Police Association (JPPA)",
             None, "Independent",
             None, None, "Active – exact dates not publicly confirmed",
             None,
             "JPPA website: https://janesvilleppa.org/; City HR: https://www.janesvillewi.gov/departments-services/police/work-for-us"),

        (20, 10, "Fire", "Janesville Professional Firefighters",
             "IAFF Local 580", "IAFF",
             None, None, "Active – contract documents require open records request",
             None,
             "Professional Fire Fighters of Wisconsin: https://www.pffw.org; City of Janesville: https://www.janesvillewi.gov"),
    ]
    conn.executemany(
        "INSERT OR REPLACE INTO agreements VALUES (?,?,?,?,?,?,?,?,?,?,?)", agreements
    )

    # ------------------------------------------------------------------ #
    # WAGE PROVISIONS                                                       #
    # (id, agreement_id, start_sal, max_sal, hr_start, hr_max,            #
    #  cum_pct, increase_notes, wage_notes)                                #
    # ------------------------------------------------------------------ #
    wage_provisions = [
        # Milwaukee Police (agreement 1)
        (1, 1,
         63564.0, 84743.0, None, None,
         15.01,
         "14.25% base increase compounding over 4 years (2023–2026); increments of 1.75%–3.25% per year; retroactive for 2023–2025",
         "Figures from prior contract base; retroactive raises paid in six-month increments. Starting salary under successor contract will be higher."),

        # Milwaukee Fire (agreement 2)
        (2, 2,
         56400.0, 106300.0, None, None,
         None,
         "Annual increases negotiated as part of 2023–2026 agreement",
         "Biweekly step schedule: entry ~$2,169–$3,647 biweekly; senior/officer up to ~$4,089 biweekly (effective Dec 24, 2023 / Pay Period 1, 2024). Annualized estimates."),

        # Madison Police (agreement 3)
        (3, 3,
         None, None, None, None,
         None,
         "Percentage increases effective January 1 each year (2022–2025)",
         "Shift differentials: $11.59/biweekly (day); $35.63/biweekly (mid-shift). S.E.T. members: additional half-hour pay per deployment."),

        # Madison Fire (agreement 4)
        (4, 4,
         None, None, None, None,
         None,
         "Annual increases tied to negotiated percentage; fire training fund $6,431 (2022)",
         "Tiller Operator Pay: 2.5% specialty premium. Apparatus Engineer 2 at Range 3."),

        # Green Bay Police (agreement 5)
        (5, 5,
         None, 144456.0, None, None,
         None,
         "City-wide step-based pay plan",
         "Average police salary ~$79,866 (2025, Salary.com). Grade max for all positions up to $140,338–$144,456. PFC incentive: $270 for passing on second attempt."),

        # Green Bay Fire (agreement 6)
        (6, 6,
         None, None, None, None,
         None,
         "Not publicly confirmed; details in city contract documents",
         None),

        # Kenosha Police (agreement 7)
        (7, 7,
         None, None, None, None,
         None,
         "~2.5% annual increases per successor agreement (est. 2026–2028)",
         "Step schedule with 5–8 steps; new officers on 352-day worked probationary period before step advancement."),

        # Kenosha Fire (agreement 8)
        (8, 8,
         None, None, None, None,
         None,
         "COLA adjustments quarterly (April 1, July 1, October 1, January 1)",
         "Paramedic Program: 121-day trial period after certification."),

        # Racine Police (agreement 9)
        (9, 9,
         None, 100000.0, None, None,
         None,
         "4% (2021); up to 3% (2022); up to 3% (2023); up to 2% (2024)",
         "Officers earn ~$100,000/year average (per city administrator). Significant dispute over healthcare and sick-leave severance."),

        # Racine Fire (agreement 10)
        (10, 10,
         None, None, None, None,
         None,
         "Not confirmed; operating under pre-2021 framework",
         "Same healthcare/retiree benefits dispute as Racine Police Association."),

        # Appleton Police (agreement 11)
        (11, 11,
         None, None, None, None,
         None,
         "Competitive wages per city employment page",
         "Non-certified new hires paid at 80% of regular salary during 720-hour WI Law Enforcement Basic Training Course."),

        # Appleton Fire (agreement 12)
        (12, 12,
         66000.0, None, 33.81, 43.14,
         None,
         "Not confirmed",
         "Starting ~$66,000/year for Firefighter/EMT; hourly $33.81–$43.14."),

        # Waukesha Police (agreement 13)
        (13, 13,
         None, None, None, None,
         None,
         "Step-based; must work 12 months per step before merit increase",
         "Lateral transfer provisions allow experienced officers to enter at higher steps."),

        # Waukesha Fire (agreement 14)
        (14, 14,
         52446.0, None, None, None,
         None,
         "Not confirmed for successor agreement",
         "Starting salary $52,446/year per 2022–2024 agreement."),

        # Oshkosh Police (agreement 15)
        (15, 15,
         None, None, None, None,
         None,
         "Step schedule in contract PDF",
         "Employment details: https://www.oshkoshpd.com/Employment/SalaryAndBenefits.aspx"),

        # Oshkosh Fire (agreement 16)
        (16, 16,
         None, None, None, None,
         None,
         "Step schedule in contract PDF",
         "Wellness incentive: covered spouses must complete online HRA wellness survey by Dec 31 each year for following year premium rate."),

        # Eau Claire Police (agreement 17)
        (17, 17,
         66560.0, 82625.0, 33.15, 41.15,
         None,
         "Not confirmed; 2025 city job posting rates",
         "Prior year posting: $32.58–$40.45/hr. 8 holidays: New Year's, Good Friday, Memorial Day, July 4, Labor Day, Thanksgiving, Christmas Eve, Christmas."),

        # Eau Claire Fire (agreement 18)
        (18, 18,
         None, None, None, None,
         None,
         "Not confirmed",
         None),

        # Janesville Police (agreement 19)
        (19, 19,
         50752.0, None, None, None,
         None,
         "Step increases and economic adjustments per JPPA labor agreement",
         "Employees hired after Jan 1, 2016 may be placed up to 5-year step initially; vacation up to 2-year step."),

        # Janesville Fire (agreement 20)
        (20, 20,
         None, None, None, None,
         None,
         "Not confirmed; open records request recommended",
         None),
    ]
    conn.executemany(
        "INSERT OR REPLACE INTO wage_provisions VALUES (?,?,?,?,?,?,?,?,?)", wage_provisions
    )

    # ------------------------------------------------------------------ #
    # BENEFIT PROVISIONS                                                    #
    # (id, agreement_id, pension_sys, emp_pct, er_pct, health_plans,      #
    #  notable_benefits, work_schedule, grievance_rights, notable_provs)   #
    # ------------------------------------------------------------------ #
    benefit_provisions = [
        # Milwaukee Police (1)
        (1, 1,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         "No furlough days through at least 2028; 16-month probationary period",
         "Rotating shifts (typically 8- or 10-hour)",
         "Limited grievance rights; discipline grievances restricted",
         "Milwaukee's 1st Class City designation gives Board of Fire & Police Commissioners broad oversight. "
         "MPA ratified agreement 83%-17%."),

        # Milwaukee Fire (2)
        (2, 2,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         "Biweekly step pay scale with officer classifications",
         "24-on/48-off (typical fire schedule)",
         "Standard grievance procedure",
         "Milwaukee 1st Class City – Fire Chief authority over departmental rules subject to agreement."),

        # Madison Police (3)
        (3, 3,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         "Shift differentials; S.E.T. deployment pay",
         "Rotating shifts",
         "Grievances over discipline are barred",
         "Wisconsin was the first state to legalize public-sector collective bargaining (1959)."),

        # Madison Fire (4)
        (4, 4,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         "Fire training fund ($6,431 in 2022); tiller operator premium",
         "24-on/48-off",
         "Standard grievance procedure",
         "Bargaining unit excludes Division Chief, Assistant Chief, Deputy Chief, and Fire Chief."),

        # Green Bay Police (5)
        (5, 5,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         "PFC fitness incentive ($270 passing on 2nd attempt)",
         "Rotating shifts",
         "No grievance rights for discipline; wages/hours escalate to Police Chief then City Council Committee within 3 working days",
         "Officers cannot file grievances to overturn discipline."),

        # Green Bay Fire (6)
        (6, 6,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         None,
         "24-on/48-off",
         "Standard grievance procedure",
         "City hired 24 firefighters in 2023 as part of staffing expansion."),

        # Kenosha Police (7)
        (7, 7,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         None,
         "Rotating shifts",
         "Officers cannot file grievances to overturn discipline",
         "Successor 3-year agreement (est. 2026–2028) approved Oct 2025; cited as one of smoothest recent negotiations."),

        # Kenosha Fire (8)
        (8, 8,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         "Juneteenth holiday pay (effective Jan 1, 2024): 8 hrs at top-step firefighter daily rate; paid out, cannot be used as leave",
         "24-on/48-off (7:15 a.m. to 7:15 a.m.); three-platoon system",
         "Standard grievance procedure",
         "Paramedic certification: 121-day trial period after obtaining certification."),

        # Racine Police (9)
        (9, 9,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "UMR HDHP (city converted plans ~2019; disputed)",
         None,
         "Rotating shifts",
         "Standard grievance procedure",
         "Multi-year dispute over healthcare and retiree benefits. City proposed capping sick-leave severance. "
         "2023 Wisconsin Act 34 clarified health insurance as mandatory bargaining subject. "
         "Dane County Circuit Court Oct 2023 ruling: retiree healthcare IS mandatory subject of bargaining."),

        # Racine Fire (10)
        (10, 10,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "HDHP (disputed; same as police dispute)",
         None,
         "24-on/48-off",
         "Standard grievance procedure",
         "IAFF Local 321 filed parallel appeal of WERC decision alongside Racine Police Association. "
         "~130 members; covers City of Racine and Burlington, WI Fire Departments."),

        # Appleton Police (11)
        (11, 11,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "UMR Standard Plan and UMR HDHP; dental; vision; APPA-specific life insurance",
         "WILEAG accredited department (115 sworn officers)",
         "Rotating shifts",
         "Standard grievance procedure",
         "Benefits booklet: '2025 APD Union Benefits Booklet' available on city employment page."),

        # Appleton Fire (12)
        (12, 12,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "UMR plans; firefighter-specific life insurance; long-term disability",
         "457(b) deferred compensation option",
         "24-on/48-off",
         "Standard grievance procedure",
         None),

        # Waukesha Police (13)
        (13, 7,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         "Lateral transfer provisions with enhanced vacation accrual",
         "Rotating shifts",
         "Grievance rights for some discipline – distinguishes Waukesha from Green Bay, Kenosha, Madison, Racine",
         "123 sworn officers."),

        # Waukesha Fire (14)
        (14, 14,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "Medical and dental",
         "Comprehensive pension package",
         "24-on/48-off; five stations",
         "Standard grievance procedure",
         "100 full-time firefighters and officers serving ~72,000 residents."),

        # Oshkosh Police (15)
        (15, 15,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         None,
         "Rotating shifts",
         "Standard grievance procedure",
         None),

        # Oshkosh Fire (16)
        (16, 16,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans with spouse HRA wellness survey incentive",
         "Wellness incentive for covered spouses",
         "24-on/48-off",
         "Standard grievance procedure",
         "Promotions (Equipment Operator, Fire Lieutenant) by Fire Chief subject to Police & Fire Commission approval; based on seniority. "
         "Excludes Assistant Chief/Battalion Chief and Chief from bargaining unit."),

        # Eau Claire Police (17)
        (17, 17,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         "8 paid holidays",
         "5 days on / 2 days off / 5 days on / 3 days off rotation (confirmed for Janesville; similar for Eau Claire)",
         "Standard grievance procedure",
         None),

        # Eau Claire Fire (18)
        (18, 18,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         None,
         "24-on/48-off",
         "Standard grievance procedure",
         None),

        # Janesville Police (19)
        (19, 19,
         "Wisconsin Retirement System (WRS)", 6.95, 14.95,
         "Medical, dental, vision, life, short-term and long-term disability; Janesville Health & Wellness Center",
         "Access to Janesville Health & Wellness Center",
         "5 days on / 2 days off / 5 days on / 3 days off rotation",
         "Standard grievance procedure",
         "City WRS contribution: 14.95%; employee: 6.95%."),

        # Janesville Fire (20)
        (20, 20,
         "Wisconsin Retirement System (WRS)", 6.95, None,
         "City group health plans",
         None,
         "24-on/48-off",
         "Standard grievance procedure",
         "Contract documents not publicly indexed; open records request to City Clerk recommended. "
         "Estimated IAFF Local 580."),
    ]
    conn.executemany(
        "INSERT OR REPLACE INTO benefit_provisions VALUES (?,?,?,?,?,?,?,?,?,?)", benefit_provisions
    )

    conn.commit()
    print(f"Database populated at: {DB_PATH}")


def main() -> None:
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")
    create_schema(conn)
    populate(conn)

    # Quick sanity check
    cur = conn.execute("""
        SELECT m.name, a.department, a.union_name, a.contract_start_year, a.contract_end_year
        FROM agreements a
        JOIN municipalities m ON m.id = a.municipality_id
        ORDER BY m.id, a.department
    """)
    print("\n--- Agreements Summary ---")
    for row in cur:
        yr = f"{row[3]}–{row[4]}" if row[3] else "Dates not confirmed"
        print(f"  {row[0]:12s} | {row[1]:6s} | {yr:12s} | {row[2]}")

    conn.close()


if __name__ == "__main__":
    main()
