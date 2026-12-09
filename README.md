# Youth Unemployment in Newfoundland and Labrador, 2000–2025

How do young people (ages 15–24) in Newfoundland and Labrador (NL) fare in the labour market compared with the rest of Canada and with older workers? This project uses 26 years of Statistics Canada data to answer that question.

## Key findings

1. **The gap with Canada has mostly closed.** In 2000, NL youth unemployment (25.4%) was 12.7 percentage points above the Canadian rate (12.7%). By 2025 the gap was 2.6 points (16.4% vs 13.8%).
2. **Young people in NL are still far more likely to be unemployed than older workers.** In 2025 the youth rate was nearly double the rate for ages 25–54 (16.4% vs 8.4%). This ratio has ranged from 1.3 to 2.0 since 2000, and 2025 was the highest year.
3. **Youth unemployment rose again in 2025.** The NL youth rate went from 14.2% in 2024 to 16.4% in 2025, while the rate for ages 25–54 stayed almost flat (8.3% to 8.4%).
4. **More young people are in the labour market.** Youth participation in NL rose from 47.5% in 2000 to 61.2% in 2025.

![Youth unemployment, NL vs Canada](charts/1_youth_unemployment_nl_vs_canada.png)

![NL unemployment by age](charts/2_nl_youth_vs_core_age.png)

## Power BI dashboard

The same findings are also built as a one-page Power BI dashboard (`nl_youth_dashboard.pbix`). The four cards show 2025 values, and they match the Python results above.

![Power BI dashboard](charts/3_powerbi_dashboard.png)

DAX measures used:

```DAX
Rate = AVERAGE(LFS[value_percent])
NL Youth Unemployment = CALCULATE([Rate], LFS[geography] = "Newfoundland and Labrador", LFS[age_group] = "15 to 24 years", LFS[indicator] = "Unemployment rate")
Canada Youth Unemployment = CALCULATE([Rate], LFS[geography] = "Canada", LFS[age_group] = "15 to 24 years", LFS[indicator] = "Unemployment rate")
NL Core Unemployment = CALCULATE([Rate], LFS[geography] = "Newfoundland and Labrador", LFS[age_group] = "25 to 54 years", LFS[indicator] = "Unemployment rate")
Gap NL vs Canada = [NL Youth Unemployment] - [Canada Youth Unemployment]
Youth to Core Ratio = DIVIDE([NL Youth Unemployment], [NL Core Unemployment])
```

## Why it matters

Progress at the provincial level can hide the fact that young people are being left further behind older workers. For organizations that run youth employment and education programs, this suggests that youth-specific support is still needed even when the overall labour market looks healthy.

## Data

- **Source:** Statistics Canada, [Table 14-10-0327-01](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1410032701), Labour force characteristics by gender and detailed age group, annual (Labour Force Survey). Released under the Statistics Canada Open Licence.
- **Selection:** Canada and Newfoundland and Labrador; ages 15–24 and 25–54; all genders; unemployment, employment and participation rates; 2000–2025.
- **Files:**
  - `data/nl_canada_labour_force_2000_2025.csv`: the raw data in tidy (long) format
  - `data/summary_unemployment.csv`: the yearly comparison table produced by the analysis

## How to run

```bash
pip install -r requirements.txt
python analysis.py
```

The script rebuilds the two charts in `charts/` and prints the key findings.

## Limitations

- The Labour Force Survey is a sample survey. Estimates for a small province and a single age group have wider margins of error, so small year-to-year changes should be read with caution.
- Annual averages hide seasonal patterns, which are strong in NL.
- The unemployment rate does not count young people who have stopped looking for work.

## Tools

Python (pandas, matplotlib), Power BI (Power Query, DAX)
