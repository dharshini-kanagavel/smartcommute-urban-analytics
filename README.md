# 🚌 SmartCommute City — Urban Transport Analytics

A complete end-to-end data analytics project simulating a city transport authority's
data team analyzing bus route performance, passenger trends, and delay patterns
across 2,000+ trips and 10 routes.

---

## 🔗 Project Links
- 📁 Dataset → `smartcommute_data/` folder
- 🐍 Python EDA → `eda_analysis.ipynb`
- 🗄️ SQL Queries → `sql_analysis.sql`
- 📊 Excel Dashboard → `smartcommute_dashboard.xlsx`
- 📈 Power BI Report → `smartcommute_powerbi.pbix`

---

## 🛠️ Tools & Skills Used

| Tool | Skills |
|------|--------|
| Python | Pandas, NumPy, Matplotlib, Seaborn, SciPy |
| MySQL | CTEs, Window Functions, Joins, Subqueries |
| Power BI | Star Schema, Power Query, Slicers, Dashboarding |
| Excel | Pivot Tables, XLOOKUP, Slicers, Charts |
| Statistics | Descriptive Stats, Hypothesis Testing, Correlation |
| Git & GitHub | Version Control, Repository Management |

---

## 📂 Project Structure

```
smartcommute-urban-analytics/
│
├── assets/
│   ├── KPI summary page.png
│   ├── Route analysis.png
│   └── Driver performance.png
│
├── smartcommute_data/
│   ├── trips.csv          → 2,000 trip records
│   ├── routes.csv         → 10 bus routes
│   ├── drivers.csv        → 30 drivers
│   └── feedback.csv       → 500 passenger feedback entries
│
├── generate_data.py       → Python script to generate dataset
├── sql_analysis.sql       → 5 advanced SQL queries
├── eda_analysis.ipynb     → Python EDA notebook
├── smartcommute_dashboard.xlsx  → Excel Dashboard
└── smartcommute_powerbi.pbix    → Power BI Report
```

---

## 📊 Project Phases

### Phase 1 — Data Generation & ETL (Python + MySQL)
- Generated realistic synthetic dataset with 2,000 trip records
- Simulated real-world factors: peak hours, weather, passenger load
- Loaded all 4 tables into MySQL using Python ETL pipeline
- Version controlled entire project using Git & GitHub

### Phase 2 — SQL Analysis (MySQL)
Wrote 5 advanced SQL queries covering:
- **Query 1** → Routes with most delays (JOIN + GROUP BY)
- **Query 2** → Rank routes by delay (Window Function — RANK)
- **Query 3** → Peak vs Non-Peak hour analysis (CTE)
- **Query 4** → Weather impact on delays (Subquery)
- **Query 5** → Driver performance with passenger feedback (CTE + JOIN + Window Function)

### Phase 3 — Python EDA & Statistics
- Distribution analysis of delays across 2,000 trips
- Hypothesis testing: t-test confirming peak hours have significantly higher delays (p < 0.05)
- Correlation analysis between passenger count and delay minutes
- 6 professional visualizations: histograms, box plots, bar charts, heatmaps, line charts

### Phase 4 — Excel Dashboard
- Pivot Table showing average delay per route with weather filter
- XLOOKUP formula for dynamic route information lookup
- Interactive slicers for filtering by weather and route
- Bar chart showing route performance

### Phase 5 — Power BI Dashboard (3 Pages)
- **Page 1 — KPI Summary:** Total trips, average delay, total revenue, on-time rate cards + bar chart + donut chart + slicer
- **Page 2 — Route Analysis:** Passenger trends, trip volume over time, zone split, weather filter
- **Page 3 — Driver Performance:** Driver stats table, top drivers by rating, complaints breakdown, shift slicer
- Star Schema data model connecting trips → routes, drivers, feedback

---

## 🖼️ Dashboard Screenshots

**Page 1 — KPI Summary**

![KPI Summary Page](assets/KPI%20summary%20page.png)

**Page 2 — Route Analysis**

![Route Analysis](assets/Route%20analysis.png)

**Page 3 — Driver Performance**

![Driver Performance](assets/Driver%20performance.png)

---

## 📌 Key Findings

- 🚨 Peak hours (8–9 AM, 5–7 PM) have **significantly higher delays** than non-peak (t-test p < 0.05)
- 🌧️ Rainy weather increases average delay compared to sunny conditions
- 🛣️ Route R004 has the **highest average delay** across all routes
- 👥 Moderate correlation found between passenger count and delay minutes
- ✅ Overall on-time rate across all 2,000 trips analyzed

---

## 💡 Business Recommendations

1. Deploy extra buses on high-delay routes during peak hours
2. Implement weather-based scheduling adjustments for rainy days
3. Focus driver training on routes with lowest passenger ratings
4. Optimize Route R004 scheduling to reduce chronic delays

---

## 👩‍💻 Author
**Dharshini**
B.E. Computer Science & Engineering — Sethu Institute of Technology
Aspiring Data Analyst | Tamil Nadu, India