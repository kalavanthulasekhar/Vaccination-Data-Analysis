# Global Vaccination Analytics Dashboard

## Power BI Visual Mapping Guide

This document specifies every visual used in the dashboard.

---

# PAGE 1 — Executive Dashboard

## Visual 1

Title:
🌍 Total Countries

Type:
Card

Measure:
Total Countries

---

## Visual 2

Title:
💉 Total Vaccines

Type:
Card

Measure:
Total Vaccines

---

## Visual 3

Title:
🦠 Total Diseases

Type:
Card

Measure:
Total Diseases

---

## Visual 4

Title:
📊 Average Coverage

Type:
Card

Measure:
Average Coverage

Format:
Percentage

---

## Visual 5

Title:
📉 Average Incidence

Type:
Card

Measure:
Average Incidence

---

## Visual 6

Title:
🏥 Total Cases

Type:
Card

Measure:
Total Cases

---

## Visual 7

Title:
🌐 WHO Regions

Type:
Card

Measure:
WHO Regions

---

## Visual 8

Title:
🚨 Critical Countries

Type:
Card

Measure:
Critical Countries

---

## Visual 9

Title:
Coverage Trend

Visual:
Line Chart

Axis:
DimDate[Year]

Values:
Average Coverage

Tooltip:
Maximum Coverage
Minimum Coverage

---

## Visual 10

Title:
Disease Trend

Visual:
Line Chart

Axis:
DimDate[Year]

Values:
Total Cases

Tooltip:
Average Incidence

---

## Visual 11

Title:
Top 10 Countries

Visual:
Clustered Bar Chart

Axis:
DimCountry[Country]

Values:
Average Coverage

Filter:
Top 10

---

## Visual 12

Title:
Bottom 10 Countries

Visual:
Clustered Bar Chart

Axis:
DimCountry[Country]

Values:
Average Coverage

Filter:
Bottom 10

---

## Visual 13

Title:
WHO Region Comparison

Visual:
Clustered Column Chart

Axis:
DimWHO[WHORegion]

Values:
Vaccines Introduced

---

## Visual 14

Title:
Country Risk Distribution

Visual:
Donut Chart

Legend:
Priority

Values:
Count of Countries

---

Slicers

Country

Year

WHO Region

Vaccine

----------------------------------------------------------

PAGE 2 — Vaccination Coverage

----------------------------------------------------------

Visual

Filled Map

Location

Country

Color

Average Coverage

----------------------------------------------------------

Visual

Line Chart

Axis

Year

Value

Average Coverage

----------------------------------------------------------

Visual

Treemap

Group

Vaccine

Values

Average Coverage

----------------------------------------------------------

Visual

Clustered Bar

Axis

Coverage Category

Values

Coverage Records

----------------------------------------------------------

Visual

Matrix

Rows

Country

Columns

Year

Values

Average Coverage

----------------------------------------------------------

Visual

Ribbon Chart

Axis

Year

Legend

Country

Values

Average Coverage

----------------------------------------------------------

PAGE 3 — Disease Burden

----------------------------------------------------------

Visual

Filled Map

Location

Country

Color

Total Cases

----------------------------------------------------------

Visual

Area Chart

Axis

Year

Values

Total Cases

----------------------------------------------------------

Visual

Stacked Bar

Axis

Disease

Values

Total Cases

----------------------------------------------------------

Visual

Scatter Plot

X

Average Coverage

Y

Average Incidence

Size

Total Cases

----------------------------------------------------------

Visual

Matrix

Rows

Disease

Columns

Year

Values

Cases

----------------------------------------------------------

Visual

Donut Chart

Legend

Disease

Values

Cases

----------------------------------------------------------

PAGE 4 — Country & WHO Region

----------------------------------------------------------

Visual

Filled Map

Location

Country

Color

Coverage

----------------------------------------------------------

Visual

Clustered Bar

Axis

WHO Region

Values

Coverage

----------------------------------------------------------

Visual

Scatter

X

Coverage

Y

Incidence

Legend

WHO Region

----------------------------------------------------------

Visual

Table

Country

Coverage

Incidence

Cases

Risk Score

----------------------------------------------------------

Visual

Heatmap

Country

Year

Coverage

----------------------------------------------------------

PAGE 5 — Vaccine Introduction

----------------------------------------------------------

Visual

Timeline

Axis

Year

Values

Introduced Vaccines

----------------------------------------------------------

Visual

Treemap

Group

WHO Region

Values

Introduced Vaccines

----------------------------------------------------------

Visual

Stacked Column

Axis

Country

Values

Introduced Vaccines

----------------------------------------------------------

Visual

Waterfall

Category

Year

Value

Introductions

----------------------------------------------------------

PAGE 6 — Vaccination Schedule

----------------------------------------------------------

Visual

Stacked Bar

Axis

Target Population

Values

Schedule Records

----------------------------------------------------------

Visual

Donut

Legend

Age Group

Values

Schedule Records

----------------------------------------------------------

Visual

Matrix

Rows

Country

Columns

Vaccine

Values

Schedule

----------------------------------------------------------

PAGE 7 — Risk Assessment

----------------------------------------------------------

Visual

Bubble Chart

X

Coverage

Y

Incidence

Size

Cases

----------------------------------------------------------

Visual

Bar Chart

Country

Risk Score

----------------------------------------------------------

Visual

Donut

Priority

Count

----------------------------------------------------------

Visual

Filled Map

Country

Priority

----------------------------------------------------------

PAGE 8 — Executive Insights

----------------------------------------------------------

Visual

Smart Narrative

Business Insights

----------------------------------------------------------

Visual

Cards

Health Score

Coverage Rating

Disease Burden

----------------------------------------------------------

Visual

Table

Recommendations

Priority

Impact

Owner

----------------------------------------------------------

Navigation Buttons

Executive

Coverage

Disease

Country

Introduction

Schedule

Risk

Insights