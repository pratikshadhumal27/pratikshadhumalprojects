"""Churn analysis: KPIs, segment tables and charts.

Run from the project root:  python -m src.analysis
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import chi2_contingency

from src.data_prep import CLEAN_PATH, HIGH_BALANCE, ROOT

FIG_DIR = ROOT / "reports" / "figures"
TABLE_DIR = ROOT / "reports" / "tables"

ORDERS = {
    "Geography": ["France", "Germany", "Spain"],
    "Gender": ["Female", "Male"],
    "AgeGroup": ["<30", "30-45", "46-60", "60+"],
    "CreditBand": ["Low", "Medium", "High"],
    "TenureGroup": ["New", "Mid-term", "Long-term"],
    "BalanceSegment": ["Zero-balance", "Low-balance", "High-balance"],
    "NumOfProducts": [1, 2, 3, 4],
    "IsActiveMember": [0, 1],
    "HasCrCard": [0, 1],
}


def segment_table(df: pd.DataFrame, column: str) -> pd.DataFrame:
    """Size, churn rate and share of all churners for each value of a column."""
    g = df.groupby(column, observed=True)["Exited"].agg(customers="count", churned="sum")
    g["churn_rate_%"] = g["churned"] / g["customers"] * 100
    g["share_of_customers_%"] = g["customers"] / len(df) * 100
    g["share_of_churners_%"] = g["churned"] / max(df["Exited"].sum(), 1) * 100
    g["risk_index"] = g["churn_rate_%"] / (df["Exited"].mean() * 100)
    order = [v for v in ORDERS.get(column, g.index) if v in g.index]
    return g.loc[order].round(2)


def kpis(df: pd.DataFrame) -> dict:
    """Headline KPIs. Returns NaN where a group is empty."""
    high = df[df["Balance"] >= HIGH_BALANCE]
    active = df.loc[df["IsActiveMember"] == 1, "Exited"].mean()
    inactive = df.loc[df["IsActiveMember"] == 0, "Exited"].mean()
    total_balance = df["Balance"].sum()
    lost_balance = df.loc[df["Exited"] == 1, "Balance"].sum()
    return {
        "customers": len(df),
        "churned": int(df["Exited"].sum()),
        "churn_rate": df["Exited"].mean() * 100,
        "high_value_customers": len(high),
        "high_value_churn_rate": high["Exited"].mean() * 100,
        "active_churn_rate": active * 100,
        "inactive_churn_rate": inactive * 100,
        "engagement_drop_ratio": inactive / active if active else float("nan"),
        "balance_lost": lost_balance,
        "balance_lost_share": lost_balance / total_balance * 100 if total_balance else float("nan"),
    }


def significance(df: pd.DataFrame) -> pd.DataFrame:
    """Chi-square test: is churn related to each segment? p < 0.05 = yes."""
    rows = []
    for col in ORDERS:
        chi2, p, dof, _ = chi2_contingency(pd.crosstab(df[col], df["Exited"]))
        rows.append({"segment": col, "chi2": round(chi2, 2), "dof": dof, "p_value": float(f"{p:.3g}")})
    return pd.DataFrame(rows).sort_values("p_value")


def bar_chart(table: pd.DataFrame, title: str, overall: float, name: str) -> None:
    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(table.index.astype(str), table["churn_rate_%"], color="#2F6690")
    ax.bar_label(bars, fmt="%.1f%%", padding=2)
    ax.axhline(overall, color="#C0392B", linestyle="--", label=f"Overall {overall:.1f}%")
    ax.set_title(title)
    ax.set_ylabel("Churn rate (%)")
    ax.set_ylim(0, table["churn_rate_%"].max() * 1.2 + 5)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(FIG_DIR / f"{name}.png", dpi=160)
    plt.close(fig)


def heatmap(df: pd.DataFrame) -> pd.DataFrame:
    pivot = df.pivot_table(
        index="Geography", columns="AgeGroup", values="Exited", aggfunc="mean", observed=True
    )[ORDERS["AgeGroup"]] * 100
    fig, ax = plt.subplots(figsize=(7, 3.8))
    image = ax.imshow(pivot, cmap="Blues")
    ax.set_xticks(range(pivot.shape[1]), pivot.columns)
    ax.set_yticks(range(pivot.shape[0]), pivot.index)
    for i in range(pivot.shape[0]):
        for j in range(pivot.shape[1]):
            value = pivot.iat[i, j]
            ax.text(j, i, f"{value:.1f}%", ha="center", va="center",
                    color="white" if value > pivot.values.max() * 0.6 else "black")
    ax.set_title("Churn rate by country and age group")
    fig.colorbar(image, label="Churn rate (%)")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "geography_age_heatmap.png", dpi=160)
    plt.close(fig)
    return pivot.round(2)


def main() -> None:
    df = pd.read_csv(CLEAN_PATH)
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)

    k = kpis(df)
    pd.Series(k).round(2).to_csv(TABLE_DIR / "kpis.csv", header=["value"], index_label="kpi")
    for col in ORDERS:
        table = segment_table(df, col)
        table.to_csv(TABLE_DIR / f"churn_by_{col}.csv")
        bar_chart(table, f"Churn rate by {col}", k["churn_rate"], f"churn_by_{col}")
    heatmap(df).to_csv(TABLE_DIR / "geography_age.csv")
    significance(df).to_csv(TABLE_DIR / "significance_tests.csv", index=False)

    profile = df.groupby("Exited")[
        ["CreditScore", "Age", "Tenure", "Balance", "NumOfProducts", "EstimatedSalary"]
    ].mean().T.round(2)
    profile.columns = ["retained", "churned"]
    profile.to_csv(TABLE_DIR / "churned_vs_retained.csv")

    # High-value churn: compare balance and salary levels
    df["SalaryLevel"] = pd.qcut(df["EstimatedSalary"], 3, labels=["Low salary", "Mid salary", "High salary"])
    matrix = df.pivot_table(index="BalanceSegment", columns="SalaryLevel", values="Exited",
                            aggfunc="mean", observed=True) * 100
    matrix.round(2).to_csv(TABLE_DIR / "balance_salary.csv")
    print("Tables saved to reports/tables, charts saved to reports/figures")


if __name__ == "__main__":
    main()
