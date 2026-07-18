"""
Customer Profitability Ranking Pipeline
American Express Campus Challenge 2026
"""
from src.preprocessing import preprocess
from src.scoring import score_customers
from src.ranking import rank_customers
from src.validation import validate_pipeline
from src.submission import create_submission

DATA_PATH = "data/campus_challenge_data.csv"
ID_COL = "id"
TOP_PCT = 0.20
OUTPUT_DIR = "outputs"
SUBMISSION_FILE = "submission_v6.xlsx"

from src.preprocessing import preprocess
from src.scoring import score_customers
from src.ranking import rank_customers
from src.validation import validate_pipeline
from src.submission import create_submission


def main():

    print("=" * 60)
    print("Customer Profitability Ranking")
    print("=" * 60)

    # -----------------------------
    # Step 1 : Preprocessing
    # -----------------------------
    _, df_norm, feature_cols = preprocess(
        data_path=DATA_PATH,
        id_col=ID_COL,
    )

    print(f"\nFeatures used: {len(feature_cols)}")

    # -----------------------------
    # Step 2 : Score customers
    # -----------------------------
    scored_df = score_customers(df_norm)

    # -----------------------------
    # Step 3 : Rank customers
    # -----------------------------
    ranked_df = rank_customers(scored_df)

    # -----------------------------
    # Step 4 : Validate output
    # -----------------------------
    validate_pipeline(
        ranked_df,
        TOP_PCT,
    )

    # -----------------------------
    # Step 5 : Generate submission
    # -----------------------------
    create_submission(
        df=ranked_df,
        id_col=ID_COL,
        output_dir=OUTPUT_DIR,
        filename=SUBMISSION_FILE,
    )

    print("\nPipeline completed successfully!")


if __name__ == "__main__":
    main()
