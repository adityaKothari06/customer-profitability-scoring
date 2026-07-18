"""
Computes the customer profitability score using
"""

import pandas as pd

# -------------------------------
# V5 WEIGHTS
# -------------------------------

WEIGHTS = {

    # ---------- Revenue ----------
    "total_spend": 0.30,
    "avg_revolve_balance": 0.18,
    "other_spend": 0.04,
    "dining_spend": 0.04,
    "entertainment_spend": 0.03,
    "airlines_spend": 0.03,
    "lodging_spend": 0.02,

    # ---------- Cost  ----------
    "lounge_access_count": 0.05,
    "rewards_points_balance": 0.02,
    "cab_benefits_usage": 0.01,
    "airline_credits_used": 0.01,
    "entertainment_credit_used": 0.01,
    "rewards_redeemed": 0.01,

    # ---------- Risk ----------
    "cancellation_calls_collect": 0.08,
    "avg_risk_score": 0.08,
    "cancellation_calls": 0.02,

    # ---------- Engagement ----------
    "login_counts": 0.03,
    "emails_clicked": 0.01,
    "emails_opened": 0.01,

    # ---------- Lending ----------
    "total_lend_line": 0.01,
    "consumer_lend_line": 0.01,

    # ---------- Weak Signals ----------
    "supplementary_accounts": 0.00,
    "active_charge_cards": 0.00,
}


def validate_weights():
    """
    Ensure weights sum to exactly 1.0.
    """

    total = sum(WEIGHTS.values())

    if abs(total - 1.0) > 1e-6:
        raise ValueError(
            f"Weight sum = {total:.6f}. Expected 1.000000"
        )

    print(f"Weight sum check : {total:.3f} ✓")


def score_customers(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate profitability score.
    """

    validate_weights()

    total_weight = sum(
        weight
        for feature, weight in WEIGHTS.items()
        if feature in df.columns
    )

    print(f"Configured weights cover : {total_weight:.3f}")

    df["profitability_score"] = sum(
        df[feature] * weight
        for feature, weight in WEIGHTS.items()
        if feature in df.columns
    )

    print("\nProfitability score distribution:")
    print(df["profitability_score"].describe().round(3))

    return df