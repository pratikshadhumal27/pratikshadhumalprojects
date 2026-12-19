# Beginner Guide: Ha project kasa banavla

## 1. Project kashabaddal ahe?
Bank che customers bank sodun jatat, tyala **churn** mhantat. Prashna asa: *konte customers jast sodun jatat?* `Exited = 1` mhanje customer gela, `0` mhanje rahila.

## 2. Step by step

### Step 1: Data samajun ghetla
`pandas` ne CSV vachli: 10,000 rows, 14 columns.
```python
df = pd.read_csv("data/raw/European_Bank.csv")
df.head()          # pahilya 5 rows
df.info()          # column types
df.isna().sum()    # missing values
```

### Step 2: Validation (data barobar ahe ka?)
Missing values, duplicate `CustomerId`, 0/1 columns madhe dusri value, chukiche age kinva balance he tapasle. Kahi problem nahi. Fakt kahi surnames madhe `?` disla.

### Step 3: Cleaning (`src/data_prep.py`)
- `Surname` kadhle: privacy sathi, ani analysis la upyog nahi.
- `Year` kadhle: sagla data 2025 cha.
- Navin segment columns banavle: `AgeGroup`, `CreditBand`, `TenureGroup`, `BalanceSegment`.

Numbers la groups madhe takayla `pd.cut` vaparto:
```python
pd.cut(df["Age"], bins=[0, 29, 45, 60, 200], labels=["<30", "30-45", "46-60", "60+"])
```

### Step 4: Analysis (`src/analysis.py`)
`Exited` madhe 0 ani 1 ahet, mhanun tyacha **average = churn rate**.
```python
df["Exited"].mean() * 100                       # 20.37
df.groupby("Geography")["Exited"].mean() * 100  # country-wise
```

### Step 5: KPIs
| KPI | Sopya bhashet |
|---|---|
| Churn rate | 100 paiki kiti gele |
| Risk index | Group cha rate / overall rate. 1 peksha jast mhanje jast risk |
| High-value churn | Balance 100,000+ aslelyanpaiki kiti gele |
| Engagement drop | Inactive rate / active rate |

Germany: 32.44 / 20.37 = 1.59.

### Step 6: Statistical test
**Chi-square test** sangto ki disnara farak yogayog asu shakto ka. `p < 0.05` asel tar relation ahe ase manto. Age, Geography, Products, Activity, Balance, Gender: ho. Credit score, Tenure, Credit card: nahi.

### Step 7: Charts
Reports sathi Matplotlib, dashboard sathi Plotly.

### Step 8: Dashboard (`app/streamlit_app.py`)
Streamlit ne fakt Python madhe web app banto.
- `st.sidebar.multiselect`: filters
- `st.metric`: KPI cards
- `st.tabs`: veg vegle sections
- `st.plotly_chart`: charts

Filter badalla ki script parat chalte ani numbers update hotat.

### Step 9: Tests ani documents
`tests/` madhe cleaning rules ani main numbers check hotat. Shevati research paper ani executive summary lihli.

## 3. Mukhya findings
1. 20.37% customers gele.
2. Germany: 32.44% (France, Spain sadharan 16%).
3. Age 46-60: 51.12%.
4. Inactive 26.85%, active 14.27%.
5. 2 products: 7.58%. 3 kinva 4 products: 80% peksha jast (pan he group lahan ahet).

## 4. Interview / viva prashna
**Ha ML prediction model ahe ka?** Nahi. He descriptive analytics ani segmentation ahe.

**Germany madhe churn ka jast?** Data karan sangat nahi. Fakt pattern disto.

**Revenue loss kiti?** Data madhe revenue nahi. 185.6 million he gelelya customers che balance ahe.

**Surname ka kadhle?** Privacy ani analysis madhe upyog nahi.

**Limitations?** Ekach veles cha snapshot; currency dileli nahi; Germany madhe ekahi zero-balance customer nahi, he data owner kade tapasayla have.

## 5. GitHub var upload kase karayche
1. Zip extract kara. `[Your Name]` ani links badla (`README.md`, `docs/`, `social/`, `LICENSE`).
2. github.com var **New repository** kara: nav `european-bank-churn-analytics`. README add karu naka.
3. Project folder madhe terminal ughda:
```bash
git init
git add .
git commit -m "European bank churn analytics project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/european-bank-churn-analytics.git
git push -u origin main
```
GitHub Desktop vaparla tari chalel. Website var drag-and-drop kelyas `.gitignore` lagu hot nahi, mhanun raw CSV upload karu naka.

**Public karnyapurvi:** processed data publish karayla Unified Mentor chi parvangi ahe ka te tapasa. Nasel tar repository private theva.

## 6. Dashboard live karne (optional)
share.streamlit.io var GitHub ne login kara, repo nivda, main file `app/streamlit_app.py` dya, Deploy kara. Milaleli link README ani LinkedIn post madhe taka.
