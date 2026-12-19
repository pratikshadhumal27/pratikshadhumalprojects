# Customer Segmentation and Churn Pattern Analytics in European Banking

Finds which retail banking customers are most likely to leave, using 10,000 records from France, Germany and Spain.

![Dashboard](reports/figures/dashboard_summary.png)

## Headline results
| KPI | Value |
|---|---|
| Overall churn rate | 20.37% |
| High-value churn rate (balance 100,000+) | 25.23% |
| Germany churn rate (risk index 1.59) | 32.44% |
| Age 46-60 churn rate | 51.12% |
| Engagement drop (inactive / active) | 1.88x |

![Churn by country and age](reports/figures/geography_age_heatmap.png)

## Dashboard features
- Churn summary, geography, age and tenure views
- High-value customer explorer with adjustable balance threshold
- Segment filters, KPIs that update with them, two-level drill-down and CSV download

## Run it
Requires Python 3.11 or newer.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

The cleaned data is included, so the dashboard works immediately. To rebuild it, put the raw `European_Bank.csv` in `data/raw/`, then:

```bash
python -m src.data_prep
python -m src.analysis
```

Tests: `pip install -r requirements-dev.txt` then `python -m pytest`

## Structure
```
app/         Streamlit dashboard
src/         cleaning and analysis code
data/        processed data (raw file is not committed)
notebooks/   step-by-step EDA
reports/     charts and result tables
docs/        research paper, executive summary, beginner guide
tests/       automated checks
```

## Documents
- [Research paper](docs/research_paper.md)
- [Executive summary](docs/executive_summary.md)
- [Beginner guide (Marathi)](docs/beginner_guide_marathi.md)

## Notes
Surnames are removed from the processed data. The dataset states no currency. Results show associations, not causes.

## Tools
Python, pandas, SciPy, Matplotlib, Plotly, Streamlit

## Author
Pratiksha Shivnath Dhumal · [LinkedIn](https://www.linkedin.com/in/pratiksha-dhumal-8a79092b0/) · [GitHub](https://github.com/pratikshadhumal27/pratikshadhumalprojects)

Project brief: Unified Mentor.
