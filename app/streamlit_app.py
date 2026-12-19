"""Interactive churn dashboard.  Run:  streamlit run app/streamlit_app.py"""
import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.analysis import ORDERS, kpis, segment_table  # noqa: E402
from src.data_prep import CLEAN_PATH  # noqa: E402

st.set_page_config(page_title="European Bank Churn Analytics", layout="wide")


@st.cache_data
def load_data() -> pd.DataFrame:
    return pd.read_csv(CLEAN_PATH)


def churn_bar(df: pd.DataFrame, column: str, title: str):
    table = segment_table(df, column).reset_index()
    table[column] = table[column].astype(str)
    fig = px.bar(table, x=column, y="churn_rate_%", text="churn_rate_%", title=title,
                 hover_data=["customers", "churned"])
    fig.update_traces(texttemplate="%{text:.1f}%", textposition="outside", cliponaxis=False)
    fig.update_layout(yaxis_title="Churn rate (%)", xaxis_type="category")
    return fig


data = load_data()
overall_rate = data["Exited"].mean() * 100

st.title("Customer Segmentation and Churn Analytics")
st.caption("European retail banking: France, Germany and Spain")

# ---- Sidebar filters ----
st.sidebar.header("Segment filters")
filtered = data
for column, label in [("Geography", "Country"), ("Gender", "Gender"), ("AgeGroup", "Age group"),
                      ("CreditBand", "Credit score band"), ("TenureGroup", "Tenure group"),
                      ("BalanceSegment", "Balance segment")]:
    options = [v for v in ORDERS[column] if v in set(data[column])]
    chosen = st.sidebar.multiselect(label, options, default=options)
    filtered = filtered[filtered[column].isin(chosen)]
activity = st.sidebar.radio("Member activity", ["All", "Active", "Inactive"])
if activity != "All":
    filtered = filtered[filtered["IsActiveMember"] == (1 if activity == "Active" else 0)]

if filtered.empty:
    st.warning("No customers match these filters. Select at least one value in each filter.")
    st.stop()

k = kpis(filtered)


def pct(value: float) -> str:
    return "n/a" if pd.isna(value) else f"{value:.1f}%"


c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Customers", f"{k['customers']:,}")
gap = k["churn_rate"] - overall_rate
c2.metric("Churn rate", pct(k["churn_rate"]),
          f"{gap:+.1f} pts vs all" if abs(gap) >= 0.05 else None, delta_color="inverse")
c3.metric("High-value churn", pct(k["high_value_churn_rate"]))
c4.metric("Risk index", f"{k['churn_rate'] / overall_rate:.2f}", help="Selection churn / overall churn")
c5.metric("Engagement drop", "n/a" if pd.isna(k["engagement_drop_ratio"]) else f"{k['engagement_drop_ratio']:.2f}x",
          help="Inactive churn rate / active churn rate")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["Summary", "Geography", "Age and tenure", "High-value explorer", "Drill-down"])

with tab1:
    left, right = st.columns(2)
    status = filtered["Exited"].map({0: "Retained", 1: "Churned"}).value_counts().reset_index()
    status.columns = ["Status", "Customers"]
    left.plotly_chart(px.pie(status, names="Status", values="Customers", hole=0.55,
                             title="Retained vs churned"))
    right.plotly_chart(churn_bar(filtered, "NumOfProducts", "Churn by number of products"))
    left.plotly_chart(churn_bar(filtered, "IsActiveMember", "Churn by activity (0 = inactive, 1 = active)"))
    right.plotly_chart(churn_bar(filtered, "Gender", "Churn by gender"))

with tab2:
    left, right = st.columns(2)
    left.plotly_chart(churn_bar(filtered, "Geography", "Churn rate by country"))
    share = segment_table(filtered, "Geography").reset_index()
    right.plotly_chart(px.bar(share, x="Geography", y=["share_of_customers_%", "share_of_churners_%"],
                              barmode="group", title="Share of customers vs share of churners",
                              labels={"value": "Share (%)", "variable": "Measure"}))
    pivot = filtered.pivot_table(index="Geography", columns="AgeGroup", values="Exited", aggfunc="mean") * 100
    pivot = pivot[[a for a in ORDERS["AgeGroup"] if a in pivot.columns]]
    st.plotly_chart(px.imshow(pivot, text_auto=".1f", color_continuous_scale="Blues",
                              title="Churn rate (%) by country and age group", aspect="auto"))

with tab3:
    left, right = st.columns(2)
    left.plotly_chart(churn_bar(filtered, "AgeGroup", "Churn by age group"))
    right.plotly_chart(churn_bar(filtered, "TenureGroup", "Churn by tenure group"))
    by_year = filtered.groupby("Tenure", as_index=False)["Exited"].mean()
    by_year["Churn rate (%)"] = by_year["Exited"] * 100
    st.plotly_chart(px.line(by_year, x="Tenure", y="Churn rate (%)", markers=True,
                            title="Churn by years with the bank"))

with tab4:
    threshold = st.slider("High-value means balance of at least (EUR)", 0, 250_000, 100_000, 5_000)
    high = filtered[filtered["Balance"] >= threshold]
    if high.empty:
        st.info("No customers above this balance.")
    else:
        lost = high[high["Exited"] == 1]
        a, b, c, d = st.columns(4)
        a.metric("High-value customers", f"{len(high):,}")
        b.metric("Churn rate", pct(high["Exited"].mean() * 100))
        c.metric("Churned", f"{len(lost):,}")
        d.metric("Balance lost (EUR)", f"{lost['Balance'].sum() / 1e6:,.1f}M")
        plot = high.assign(Status=high["Exited"].map({0: "Retained", 1: "Churned"}))
        st.plotly_chart(px.scatter(plot, x="EstimatedSalary", y="Balance", color="Status",
                                   opacity=0.5, title="Salary vs balance"))
        st.subheader("Top churned customers by balance")
        st.dataframe(lost.nlargest(50, "Balance")[
            ["CustomerId", "Geography", "Gender", "Age", "Balance", "EstimatedSalary",
             "NumOfProducts", "IsActiveMember"]], hide_index=True)

with tab5:
    first = st.selectbox("Group by", list(ORDERS), index=0)
    second = st.selectbox("Then by", [c for c in ORDERS if c != first], index=1)
    drill = filtered.groupby([first, second])["Exited"].agg(customers="count", churned="sum").reset_index()
    drill["churn_rate_%"] = (drill["churned"] / drill["customers"] * 100).round(2)
    st.dataframe(drill.sort_values("churn_rate_%", ascending=False), hide_index=True)
    st.caption("Treat segments with very few customers with caution.")
    st.download_button("Download filtered customers (CSV)", filtered.to_csv(index=False),
                       "filtered_customers.csv", "text/csv")
