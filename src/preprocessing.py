"""
Preprocessing pipeline for the American Express Campus Challenge.
"""

import warnings
import numpy as np
import pandas as pd
from sklearn.preprocessing import MinMaxScaler

warnings.filterwarnings("ignore")

COLUMN_RENAME = {
    "f1":"avg_revolve_balance",
    "f2":"cancellation_calls_collect",
    "f3":"cancellation_calls",
    "f4":"rewards_points_balance",
    "f5":"other_spend",
    "f6":"airlines_spend",
    "f7":"total_spend",
    "f8":"entertainment_spend",
    "f9":"lodging_spend",
    "f10":"dining_spend",
    "f11":"avg_risk_score",
    "f12":"login_counts",
    "f13":"airline_credits_used",
    "f14":"entertainment_credit_used",
    "f15":"cab_benefits_usage",
    "f16":"lounge_access_count",
    "f17":"total_lend_line",
    "f18":"consumer_lend_line",
    "f19":"supplementary_accounts",
    "f20":"active_charge_cards",
    "f21":"rewards_redeemed",
    "f22":"emails_opened",
    "f23":"emails_clicked",
}

BENEFIT_COLS = [
    "lounge_access_count",
    "airline_credits_used",
    "cab_benefits_usage",
    "entertainment_credit_used",
    "cancellation_calls",
    "cancellation_calls_collect",
]

FLIP_FEATURES = [
    "cancellation_calls",
    "cancellation_calls_collect",
    "rewards_points_balance",
    "lounge_access_count",
    "airline_credits_used",
    "cab_benefits_usage",
    "entertainment_credit_used",
    "avg_risk_score",
    "rewards_redeemed",
    "total_benefit_cost",
    "points_liability_ratio",
    "collection_risk_flag",
]

def preprocess(data_path:str,id_col:str="id"):
    # STEP 1
    df = pd.read_csv(data_path)

    attr_cols=[c for c in df.columns if c!=id_col]
    num_cols=df[attr_cols].select_dtypes(include=[np.number]).columns.tolist()

    # STEP 2
    dup=df[id_col].duplicated().sum()
    if dup>0:
        df=df.drop_duplicates(subset=id_col,keep="first")

    # STEP 4
    existing={k:v for k,v in COLUMN_RENAME.items() if k in df.columns}
    df=df.rename(columns=existing)
    feature_cols=list(existing.values())

    # STEP 5
    for col in feature_cols:
        if col not in df.columns:
            continue
        if df[col].isna().sum()==0:
            continue
        if col in BENEFIT_COLS:
            df[col]=df[col].fillna(0)
        else:
            df[col]=df[col].fillna(df[col].median())

    # STEP 6
    df_clean=df.copy()
    for col in feature_cols:
        if col not in df_clean.columns:
            continue
        p01=df_clean[col].quantile(0.01)
        p99=df_clean[col].quantile(0.99)
        df_clean[col]=df_clean[col].clip(lower=p01,upper=p99)

    df_eng=df_clean.copy()

    # STEP 8
    available_features=[c for c in feature_cols if c in df_eng.columns]
    engineered=[
        "total_benefit_cost","spend_efficiency","high_margin_spend",
        "safe_revolve","engagement_composite","relationship_depth",
        "collection_risk_flag","points_liability_ratio"
    ]
    leaked=[c for c in available_features if c in engineered]
    assert len(leaked)==0,f"Engineered features found: {leaked}"

    scaler=MinMaxScaler(feature_range=(0,100))
    df_norm=df_eng[[id_col]].copy()
    df_norm[available_features]=scaler.fit_transform(df_eng[available_features])

    # STEP 9
    for col in FLIP_FEATURES:
        if col in df_norm.columns:
            df_norm[col]=100-df_norm[col]

    return df_clean,df_norm,feature_cols
