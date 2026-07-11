# 🌍 Global Vaccination Analytics

# Power BI Data Model

## Star Schema Design

This project follows a **Star Schema** architecture.

Dimension tables are connected to multiple fact tables using one-to-many relationships.

---

# Data Model

                         DimCountry
                              │
         ┌────────────────────┼─────────────────────┐
         │                    │                     │
         │                    │                     │
 FactCoverage         FactIncidence        FactReportedCases
         │                    │                     │
         └────────────────────┼─────────────────────┘
                              │
                           DimDate

DimVaccine
      │
      ├────────────── FactCoverage
      ├────────────── FactVaccinationSchedule
      └────────────── FactVaccineIntroduction

DimWHO
      │
      └────────────── FactVaccineIntroduction

DimCountry
      │
      └────────────── FactResourceAllocation

---

# Relationship Details

## 1. Country Relationships

DimCountry[CountryCode]
        →
FactCoverage[code]

Relationship

One-to-Many

Cross Filter

Single

---------------------------------------------------

DimCountry[CountryCode]
        →
FactIncidence[code]

---------------------------------------------------

DimCountry[CountryCode]
        →
FactReportedCases[code]

---------------------------------------------------

DimCountry[CountryCode]
        →
FactVaccineIntroduction[code]

---------------------------------------------------

DimCountry[CountryCode]
        →
FactVaccinationSchedule[code]

---------------------------------------------------

DimCountry[Country]
        →
FactResourceAllocation[name]

---

# Date Relationships

DimDate[Year]

↓

FactCoverage[year]

---------------------------------------------------

DimDate[Year]

↓

FactIncidence[year]

---------------------------------------------------

DimDate[Year]

↓

FactReportedCases[year]

---------------------------------------------------

DimDate[Year]

↓

FactVaccineIntroduction[year]

---

# Vaccine Relationships

DimVaccine[VaccineCode]

↓

FactCoverage[antigen]

---------------------------------------------------

DimVaccine[Vaccine]

↓

FactVaccinationSchedule[vaccine_description]

---------------------------------------------------

DimVaccine[Vaccine]

↓

FactVaccineIntroduction[vaccine]

---

# WHO Relationships

DimWHO[WHORegion]

↓

FactVaccineIntroduction[who_region]

---

# Relationship Cardinality

Dimension Tables

DimCountry

DimDate

DimVaccine

DimWHO

↓

Fact Tables

FactCoverage

FactIncidence

FactReportedCases

FactVaccineIntroduction

FactVaccinationSchedule

FactResourceAllocation

---

# Relationship Type

All relationships

One → Many

Single Direction

Reason

Avoid ambiguity

Improve performance

Prevent circular filtering

---

# Data Model Best Practices

✓ Use Dimension tables for slicers.

✓ Use Measures instead of calculated columns where possible.

✓ Hide technical key columns after relationships are created.

✓ Disable Auto Date/Time in Power BI.

✓ Keep all DAX measures inside the Measures table.

✓ Use star schema rather than snowflake schema.

✓ Keep cross-filter direction Single unless a business requirement needs Both.

---

# Fact Tables

FactCoverage

Contains yearly vaccination coverage.

FactIncidence

Contains disease incidence rates.

FactReportedCases

Contains yearly disease case counts.

FactVaccineIntroduction

Contains vaccine introduction information.

FactVaccinationSchedule

Contains vaccination schedules.

FactResourceAllocation

Contains calculated risk scores and priorities.

---

# Dimension Tables

DimCountry

Country Name

Country Code

DimDate

Year

DimVaccine

Vaccine

Antigen

DimWHO

WHO Region

---

# Performance Tips

✔ Hide surrogate keys from report view.

✔ Create all measures in a dedicated Measures table.

✔ Use numeric keys when possible.

✔ Reduce unnecessary calculated columns.

✔ Prefer measures over duplicated aggregations.

✔ Refresh only changed data when possible.

---

# Final Model

The model follows a clean star schema and is optimized for:

• Executive dashboards

• Cross-filtering

• Drill-through reports

• DAX calculations

• Power BI performance

• Future scalability
