# Verification record

## Sales corrections checked on December 30, 2026

The Word report and [project guide](PROJECT_GUIDE.md) use the corrected totals. The saved Power BI dashboard and the original screenshots still show the old country and customer totals. The cube and PBIX file are unchanged. These checks use the cube definition and the figures visible in the coursework report. No live SSAS query or dashboard refresh was performed.

### Country totals

In `Adventure Works DW2019.cube`, both sales measure groups link to Sales Territory. Only Internet sales link to Customer. Using customer country with combined sales repeats the full RM 80.45M reseller total in each group. The “Unknown” row is that same amount and must not be added again.

Figure 34 gives channel sales by sales territory. Add both channels for each territory and combine Southwest, Northwest, Southeast, Northeast and Central for the United States. Sum the unrounded amounts before rounding to millions. The US margin is an approximation using the regional margins weighted by sales.

| Sales territory country | Combined sales | Gross profit margin |
| --- | ---: | ---: |
| United States | RM 63.00M | about 7.1% |
| Canada | RM 16.36M | 6.16% |
| Australia | RM 10.66M | 33.57% |
| United Kingdom | RM 7.67M | 18.21% |
| France | RM 7.25M | 14.47% |
| Germany | RM 4.88M | 22.06% |
| **Total** | **RM 109.81M** | **11.43%** |

The channel totals reconcile to RM 29.36M in Internet sales plus RM 80.45M in reseller sales. The United States accounts for 57.4% of sales in this sample dataset. The sample cannot establish market share.

### Customer groups

To check the historical matrix in Figure 31, subtract the repeated reseller amount shown in its “Unknown” row from each populated gender and marital status intersection. Exclude the “Unknown” row. Sum the remaining amounts by gender and then separately by marital status. Calculate percentages before rounding the amounts to millions.

| Breakdown | First group | Second group | Internet sales total |
| --- | --- | --- | ---: |
| Gender | Female RM 14.81M (50.5%) | Male RM 14.55M (49.5%) | RM 29.36M |
| Marital status | Married RM 15.19M (51.7%) | Single RM 14.17M (48.3%) | RM 29.36M |

For a new analysis, use Internet sales directly for each customer breakdown.

### Regional growth and margins

- Figure 30 shows sales growth of about 89% in Northwest and about 52% in Central from 2021 to 2023. Each rate is the change in sales divided by 2021 sales.
- Figure 34 shows RM 2.89M in Internet sales for Germany. The lowest regional margins range from 1.16% to 1.79%.
- Figure 33 shows unchanged gross profit margins of 41.15% for Internet sales, 0.58% for reseller sales and 11.43% overall.

## Original offline structure check

Date: 2026-10-17. Environment: Windows, Python 3.10.9; isolated environment with access to installed scientific packages.

From the repository root:

```bash
python -B docs/verify_offline.py
```

Captured output: [results.txt](results.txt).

XML and saved PBIX structure verified only. No disposable SQL Server/SSAS environment or Power BI GUI session was available; report metrics were not recomputed.

The check script is included so the scope is inspectable. No credentials, paid services or personal enrollment records were used.

## Historical screenshot provenance

`assets/historical-profitability.png` is the original `word/media/image35.png` embedded in the committed coursework report. The verification script extracts it unchanged. It was visually inspected for readability and contains aggregate sample-data metrics, with no staff records or credentials. It is not evidence of a new Power BI session or refreshed calculation.
