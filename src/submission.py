"""
submission.py

Creates the final competition submission file.
"""

import os
import pandas as pd


def create_submission(
    df: pd.DataFrame,
    id_col: str,
    output_dir: str,
    filename: str = "submission.xlsx",
):
    """
    Create the competition submission file in Excel format.
    """

    # Keep only required columns
    submission = df[[id_col, "profitability_score"]].copy()

    # Sort by customer ID
    submission = submission.sort_values(by=id_col).reset_index(drop=True)

    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Ensure .xlsx extension
    if not filename.endswith(".xlsx"):
        filename = filename.replace(".csv", "") + ".xlsx"

    output_path = os.path.join(output_dir, filename)

    # Save as Excel
    submission.to_excel(output_path, index=False)

    print("\n" + "=" * 60)
    print("SUBMISSION CREATED")
    print("=" * 60)
    print(f"Saved to : {output_path}")
    print(f"Rows     : {len(submission):,}")

    return submission