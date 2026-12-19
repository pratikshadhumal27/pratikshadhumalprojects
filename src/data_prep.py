"""Validate the raw bank data, clean it and add segmentation columns.

Run from the project root:  python -m src.data_prep
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "European_Bank.csv"
CLEAN_PATH = ROOT / "data" / "processed" / "european_bank_clean.csv"

BINARY_COLUMNS = ["HasCrCard", "IsActiveMember", "Exited"]
HIGH_BALANCE = 100_000  # balance at or above this = high-value customer


def validate(df: pd.DataFrame) -> None:
    """Stop with a clear error if the data breaks a basic rule."""
    problems = []
    if df.isna().any().any():
        problems.append("missing values found")
    if df["CustomerId"].duplicated().any():
        problems.append("duplicate CustomerId found")
    for col in BINARY_COLUMNS:
        if not df[col].isin([0, 1]).all():
            problems.append(f"{col} has values other than 0/1")
    if not df["Geography"].isin(["France", "Spain", "Germany"]).all():
        problems.append("unknown Geography")
    if not df["Gender"].isin(["Male", "Female"]).all():
        problems.append("unknown Gender")
    if not df["NumOfProducts"].between(1, 4).all():
        problems.append("NumOfProducts outside 1-4")
    if not df["CreditScore"].between(300, 900).all():
        problems.append("CreditScore outside 300-900")
    if not df["Age"].between(18, 100).all():
        problems.append("Age outside 18-100")
    if (df["Balance"] < 0).any():
        problems.append("negative Balance")
    if problems:
        raise ValueError("Validation failed: " + "; ".join(problems))


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Drop non-analytical columns and add segment columns."""
    validate(df)
    # Surname identifies people and adds nothing. Year is the same in every row.
    out = df.drop(columns=["Surname", "Year"], errors="ignore").copy()

    out["AgeGroup"] = pd.cut(
        out["Age"], bins=[0, 29, 45, 60, 200], labels=["<30", "30-45", "46-60", "60+"]
    )
    out["CreditBand"] = pd.cut(
        out["CreditScore"], bins=[0, 579, 719, 1000], labels=["Low", "Medium", "High"]
    )
    out["TenureGroup"] = pd.cut(
        out["Tenure"], bins=[-1, 2, 6, 100], labels=["New", "Mid-term", "Long-term"]
    )
    out["BalanceSegment"] = "Low-balance"
    out.loc[out["Balance"] == 0, "BalanceSegment"] = "Zero-balance"
    out.loc[out["Balance"] >= HIGH_BALANCE, "BalanceSegment"] = "High-balance"
    return out


def main() -> None:
    df = clean(pd.read_csv(RAW_PATH))
    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN_PATH, index=False)
    print(f"Saved {len(df):,} rows, {df.shape[1]} columns to {CLEAN_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
