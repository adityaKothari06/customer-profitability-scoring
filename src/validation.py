"""
validation.py

Validation utilities for the Customer Profitability Ranking project.
"""

import pandas as pd


def validate_scores(df: pd.DataFrame):
    """
    Validate profitability score distribution.
    """

    if "profitability_score" not in df.columns:
        raise ValueError("profitability_score column not found.")

    print("\nProfitability Score Summary")
    print("-" * 40)
    print(df["profitability_score"].describe().round(3))


def validate_ranking(df: pd.DataFrame, top_pct: float):
    """
    Validate ranking and Top-X% flag.
    """

    expected = int(len(df) * top_pct)
    actual = int(df["top_20_flag"].sum())

    print("\nRanking Validation")
    print("-" * 40)
    print(f"Customers           : {len(df):,}")
    print(f"Expected Top {int(top_pct*100)}% : {expected:,}")
    print(f"Flagged Customers   : {actual:,}")

    if actual != expected:
        raise ValueError(
            f"Expected {expected} flagged customers, got {actual}."
        )

    print("Validation Passed ✓")


def validate_pipeline(df: pd.DataFrame, top_pct: float):
    """
    Run all validation checks.
    """

    validate_scores(df)
    validate_ranking(df, top_pct)