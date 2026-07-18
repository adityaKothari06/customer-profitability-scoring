# Customer Profitability Ranking
### American Express Campus Challenge 2026

## Overview

This project was developed as part of the **American Express Campus Challenge 2026**. The objective was to rank **500,000 Premier Card customers** based on profitability using only the **23 original masked variables** provided in the dataset.

Instead of training a machine learning model, the solution follows a **business-driven weighted scoring framework**, where customer profitability is estimated using normalized feature values and carefully tuned business weights.

The final solution achieved a **0.824 leaderboard score**, correctly identifying a large proportion of the actual top 20% most profitable customers.

---

## Problem Statement

Given historical customer data, assign every customer a continuous profitability score.

Evaluation was based on the overlap between:

- Predicted Top 20% Customers
- Actual Top 20% Customers

Higher overlap resulted in a better leaderboard score.

---

## Project Pipeline

```
Load Dataset
      │
      ▼
Data Quality Audit
      │
      ▼
Rename Features
      │
      ▼
Missing Value Imputation
      │
      ▼
Winsorization
      │
      ▼
Min-Max Normalization
      │
      ▼
Direction Correction
      │
      ▼
Weighted Profitability Scoring
      │
      ▼
Customer Ranking
      │
      ▼
Top 20% Selection
      │
      ▼
Submission Generation
```

---

## Repository Structure

```
customer-profitability-ranking/
│
├── main.py
├── README.md
├── requirements.txt
│
├── data/
│
├── outputs/
│
└── src/
    ├── preprocessing.py
    ├── scoring.py
    ├── validation.py
    └── submission.py
```

---

## Feature Engineering

No engineered features were used in the final submission.

The competition rules required using only the original **23 provided variables**, therefore all engineered features were removed before the final leaderboard submissions.

---

## Preprocessing

The preprocessing pipeline performs:

- Feature renaming
- Missing value imputation
- Winsorization (1st–99th percentile)
- Min-Max normalization (0–100)
- Direction correction for cost/risk features

---

## Profitability Scoring

Customer profitability is computed as a weighted sum of normalized features.

The highest weights were assigned to:

- Total Spend
- Average Revolve Balance

Risk-related variables were assigned moderate weights after experimentation showed that over-emphasizing risk reduced leaderboard performance.

---

## Experimentation

Several weight configurations were evaluated throughout the competition.

| Version | Score |
|----------|------:|
| v2 | 0.750 |
| v3 | 0.733 |
| v4 | 0.805 |
| v5 | **0.824** |
| v6 | 0.823 |
| v6 | 0.838 |

The experiments demonstrated that customer spending behaviour contributed more to profitability than aggressive weighting of risk-related features.

---

## Key Insights

- Total Spend was the strongest profitability signal.
- Average Revolve Balance was the second most important feature.
- Increasing the weights of risk features reduced leaderboard performance.
- Supplementary Accounts and Active Charge Cards contributed very little to profitability.
- Performance plateaued after Version 5, indicating convergence to an effective weight configuration.

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib

---

## Results

- Dataset Size: **500,000 customers**
- Features Used: **23**
- Final Leaderboard Score: **0.838**
- Ranking Method: Weighted Business Scoring Framework

---

## Author

**Aditya Kothari**

B.Tech Computer Science (AI)
PEC University of Technology