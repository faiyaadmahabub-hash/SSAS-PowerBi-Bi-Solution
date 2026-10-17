# AdventureWorks BI — SSAS Cube & Power BI

A coursework business-intelligence solution built around the AdventureWorks sample data warehouse. It defines a multidimensional SSAS model and Power BI reports for exploring sales, customer segments and channel profitability.

**Status:** model and report source inspected; no fresh cube deployment or Power BI refresh was performed. Report figures are sample-data analysis, not evidence of real business impact.

![Historical profitability dashboard from the coursework report](docs/assets/historical-profitability.png)

*Original Power BI screenshot extracted unchanged from `BIS Report - Faiyad Mahabub.docx` (`word/media/image35.png`). These are historical AdventureWorks sample-data figures, not newly refreshed results or real company performance.*

## What is implemented

- Two cube measure groups: **Fact Internet Sales** and **Fact Reseller Sales**.
- Seven dimension definition files covering customers, dates, products, categories, subcategories, promotions and sales territory.
- Seven MDX calculated measures, including total sales/cost, channel gross profit margins and cost ratio.
- Two saved Power BI pages: **Market Analytics** (3 visuals) and **Financial Performance** (5 visuals).

```mermaid
flowchart LR
    A[AdventureWorksDW sample database] --> B[SSAS data source and dimensions]
    B --> C[OLAP cube and MDX calculations]
    C --> D[Power BI report pages]
```

## Open and run

Use SQL Server with the AdventureWorksDW2019 sample database, SSAS in multidimensional mode, Visual Studio with Analysis Services Projects and Power BI Desktop.

1. Open `BS 2411 Lab 2 Demo.sln`.
2. Update `Adventure Works DW2019.ds` and deployment settings for your disposable local environment.
3. Build, deploy and process the cube.
4. Open `Business Intelligence Systems Assignment.pbix`, update its connection and refresh.

The repository includes model definitions and a report, not a provisioned database. Exact paths, permissions and server configuration require local setup.

## Verified source evidence

```bash
python docs/verify_offline.py
```

The standard-library check parses the actual XML definitions, enumerates the seven calculated measures and inspects the PBIX ZIP/layout. It confirms two saved report pages; it does not validate MDX execution or refreshed numbers. [Captured results](docs/results.txt).

## Interpretation and limits

The included written report contains historical analyses of the sample dataset. Geographic sales proportions must not be described as market share without external market totals. Sharp changes near an incomplete reporting period also need coverage checks before being interpreted as a real decline. Model calculations need denominator/empty-cell validation when deployed.

This project demonstrates model/report construction and analytical reasoning with Microsoft's sample data. Live database access, cube processing and dashboard screenshots were unavailable in this review.

## Documentation

- [Detailed model, historical write-up and setup](docs/PROJECT_GUIDE.md)
- [Verification and runtime prerequisites](docs/VERIFICATION.md)
- Original authored coursework report: `BIS Report - Faiyad Mahabub.docx`

AdventureWorks is Microsoft sample material; source data and software retain their original attribution.
