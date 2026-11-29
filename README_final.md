# International Sustainability & Environmental Data Analytics
## Climate Change & Economic Decoupling — Team 1

### Project overview
This project investigates the relationship between economic growth and greenhouse gas (GHG) emissions across 43 selected countries from 1990 to 2020.

The main research question is:

> To what extent have countries been able to achieve economic growth while reducing greenhouse gas emissions between 1990 and 2020?

The project combines economic data from the United Nations Statistics Division (UNSD) National Accounts Main Aggregates with GHG emissions data from the UNFCCC.

### Key results
- **Analysis period:** 1990–2020
- **Countries:** 43
- **Country-year observations:** 1,333
- **Aggregate GDP change:** +69.84%
- **Aggregate GHG change:** −20.02%
- **Absolute decoupling:** 35 countries
- **Relative decoupling:** 7 countries
- **No GDP growth classification:** 1 country (Ukraine)
- **Pearson correlation of annual GDP and GHG growth:** 0.5314
- **Simple regression R²:** 0.2824

### Methodology
1. Collect UNFCCC GHG and UNSD GDP data.
2. Validate time periods, units, country coverage and data quality.
3. Standardise country names and identifiers.
4. Reshape annual observations into country-year format.
5. Merge GDP and GHG data using country and year.
6. Calculate GDP growth, GHG change and GHG intensity.
7. Classify absolute and relative decoupling.
8. Calculate Pearson correlation and regression benchmark using annual growth rates.
9. Present results through an interactive dashboard.
10. Interpret country and regional patterns.

### Data sources
- **UNFCCC:** greenhouse gas emissions, total GHG excluding LULUCF, kt CO2e.
- **UNSD National Accounts Main Aggregates:** GDP at constant 2020 prices, USD.

### Repository structure
```text
.
├── GHG.xlsx
├── GPD.xlsx
├── Merged files.xlsx
├── clean_ghg_gdp.csv
├── merge_code.py
├── Data Collection report.docx
├── requirements.txt
├── reports/
│   └── research_and_interpretation.md
└── src/
    ├── first_analysis.py
    └── pandas_practice.py
```

### Data integration
The integration script:
- standardises column names;
- maps the two documented country-name aliases:
  - United States of America → United States
  - United Kingdom of Great Britain and Northern Ireland → United Kingdom;
- excludes the regional aggregate European Union (Convention);
- reshapes the annual data into country-year observations;
- performs a one-to-one inner join on Country + Year;
- checks missing values and duplicate country-year records;
- exports the merged workbook together with merge notes and unmatched entities.

### Dashboard
The project includes the **Climate & economy observatory**, an interactive dashboard aligned with the Task 3 analytical benchmark.

The dashboard supports:
- region filtering;
- country filtering;
- analysis-period and year selection;
- indicator selection;
- display of GDP change, GHG change, Pearson r and regression R²;
- access/export of the underlying analytical data.

### Reproducibility
The analysis is designed to be reproducible using Python and the project data files. The final submission should include the final versions of all team members' cleaning, statistical-analysis and dashboard code, with the dashboard branch merged or clearly documented.

### Important scope limitations
The results apply only to the 43-country matched sample. The GHG data exclude LULUCF. The main decoupling classification compares 1990 with 2020 and therefore does not prove continuous decoupling throughout every year. The 2020 endpoint was also affected by the COVID-19 pandemic. Correlation and regression results describe association, not causation.

### Team
- Ali Fahad
- Aliyeva Fidan
- Aschenbrenner András
- Ben Issa Mazen
- Dhip Herak Barua
- Yaktine Aymen
