"""
Ranks customers based on profitability score
and flags the top 20%.
"""

import pandas as pd


TOP_PCT = 0.20


def rank_customers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Rank customers and create Top-20% flag.
    """

    print("\n" + "=" * 60)
    print("STEP 11 — RANK CUSTOMERS")
    print("=" * 60)

    df = (
        df.sort_values(
            by="profitability_score",
            ascending=False
        )
        .reset_index(drop=True)
    )

    df["rank"] = range(1, len(df) + 1)

    cutoff = int(len(df) * TOP_PCT)

    df["top_20_flag"] = (
        df["rank"] <= cutoff
    ).astype(int)

    score_cutoff = df.loc[
        cutoff - 1,
        "profitability_score"
    ]

    print(f"Total customers      : {len(df):,}")
    print(f"Top 20% cutoff rank  : {cutoff:,}")
    print(f"Flagged customers    : {df['top_20_flag'].sum():,}")
    print(f"Score at cutoff      : {score_cutoff:.3f}")

    return df