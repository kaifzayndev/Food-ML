"""
Fast Food Dataset Analysis — 10 Questions
=========================================
Cleans, analyzes, summarizes, and scores `DATASET/fastfood dataset.csv`
to answer all 10 questions in `QUESTIONS/10 Questions.pdf`.
"""

from pathlib import Path
import numpy as np
import pandas as pd


def load_data() -> pd.DataFrame:
    """Load the raw fast food dataset relative to the project root."""
    data_path = Path(__file__).resolve().parent.parent / "DATASET" / "fastfood dataset.csv"
    return pd.read_csv(data_path)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Perform data cleaning and feature engineering:
    1. Trim leading/trailing whitespace from string columns.
    2. Audit missing values (fiber: 12, protein: 1, vit_a: 214, vit_c: 210, calcium: 210).
    3. Audit and remove exact duplicate rows (2 exact duplicates in Taco Bell).
    4. Add calculated columns:
       - `item_type`: 'Salad' if 'salad' appears in item name, else 'Other'
         (because raw `salad` column has all rows labeled 'Other').
       - `protein_per_100_cal`: (protein / calories) * 100.
       - `health_risk_score`: 0-100 Min-Max composite of calories, total_fat,
         sat_fat, trans_fat, cholesterol, and sodium.
    """
    cleaned = df.copy()
    for col in ["restaurant", "item", "salad"]:
        cleaned[col] = cleaned[col].astype(str).str.strip()

    raw_rows = len(cleaned)
    dup_count = int(cleaned.duplicated().sum())
    missing_summary = cleaned.isna().sum()
    missing_summary = missing_summary[missing_summary > 0]

    # Remove exact duplicate rows so items are not double-counted
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    # Calculated columns
    cleaned["item_type"] = np.where(
        cleaned["item"].str.contains("salad", case=False, na=False),
        "Salad",
        "Other",
    )
    cleaned["protein_per_100_cal"] = (cleaned["protein"] / cleaned["calories"]) * 100

    risk_cols = ["calories", "total_fat", "sat_fat", "trans_fat", "cholesterol", "sodium"]
    norm_risk = pd.DataFrame(index=cleaned.index)
    for col in risk_cols:
        norm_risk[col] = (cleaned[col] - cleaned[col].min()) / (
            cleaned[col].max() - cleaned[col].min()
        )
    cleaned["health_risk_score"] = norm_risk.mean(axis=1) * 100

    print("=" * 70)
    print("DATA CLEANING & AUDIT SUMMARY")
    print("=" * 70)
    print(f"Raw rows: {raw_rows} | Exact duplicates removed: {dup_count} | Clean rows: {len(cleaned)}")
    print("Missing values (retained as NaN; averages ignore NaN):")
    print(missing_summary.to_string())
    print(f"Raw 'salad' column unique values: {df['salad'].unique().tolist()}")
    print("Added calculated column 'item_type' (Salad vs Other from item name).\n")

    return cleaned


def main() -> None:
    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 120)

    raw_df = load_data()
    df = clean_data(raw_df)

    # -------------------------------------------------------------------------
    # Q1: Which restaurant has the highest number of food items in the dataset?
    # -------------------------------------------------------------------------
    print("=" * 70)
    print("Q1. Restaurant with the highest number of food items")
    print("=" * 70)
    q1 = df["restaurant"].value_counts()
    print(q1.to_string())
    print(f"\nAnswer: {q1.index[0]} ({q1.iloc[0]} unique items; 115 before deduplication)\n")

    # -------------------------------------------------------------------------
    # Q2: Which food items have the highest number of calories? Top 10 items.
    # -------------------------------------------------------------------------
    print("=" * 70)
    print("Q2. Top 10 food items with the highest calories")
    print("=" * 70)
    q2 = df.sort_values(by=["calories", "item"], ascending=[False, True])[
        ["restaurant", "item", "calories"]
    ]
    print(q2.head(11).to_string(index=False))
    print("(Note: 10th place is tied at 1,220 calories.)\n")

    # -------------------------------------------------------------------------
    # Q3: What is the average calorie count of food items for each restaurant?
    # -------------------------------------------------------------------------
    print("=" * 70)
    print("Q3. Average calorie count for each restaurant")
    print("=" * 70)
    q3 = df.groupby("restaurant")["calories"].mean().sort_values(ascending=False).round(2)
    print(q3.to_string())
    print()

    # -------------------------------------------------------------------------
    # Q4: Which restaurant offers food items with the highest average protein?
    # -------------------------------------------------------------------------
    print("=" * 70)
    print("Q4. Restaurant with the highest average protein content")
    print("=" * 70)
    q4 = df.groupby("restaurant")["protein"].mean().sort_values(ascending=False).round(2)
    print(q4.to_string())
    print(f"\nAnswer: {q4.index[0]} ({q4.iloc[0]} g average protein)\n")

    # -------------------------------------------------------------------------
    # Q5: Which restaurant has the highest & lowest average total fat?
    # -------------------------------------------------------------------------
    print("=" * 70)
    print("Q5. Highest and lowest average total fat by restaurant")
    print("=" * 70)
    q5 = df.groupby("restaurant")["total_fat"].mean().sort_values(ascending=False).round(2)
    print(q5.to_string())
    print(f"\nHighest: {q5.index[0]} ({q5.iloc[0]} g)")
    print(f"Lowest:  {q5.index[-1]} ({q5.iloc[-1]} g)\n")

    # -------------------------------------------------------------------------
    # Q6: Which food items contain the highest amount of sugar & their calories?
    # -------------------------------------------------------------------------
    print("=" * 70)
    print("Q6. Food items with the highest amount of sugar and their calories")
    print("=" * 70)
    q6 = df.sort_values(by=["sugar", "calories"], ascending=[False, False])[
        ["restaurant", "item", "sugar", "calories"]
    ].head(10)
    print(q6.to_string(index=False))
    print()

    # -------------------------------------------------------------------------
    # Q7: How does the type of food item (salad or other) affect avg calories,
    #     fat, carbohydrates, and protein?
    # -------------------------------------------------------------------------
    print("=" * 70)
    print("Q7. Effect of food item type (Salad vs Other) on nutrition")
    print("=" * 70)
    q7 = (
        df.groupby("item_type")[["calories", "total_fat", "total_carb", "protein"]]
        .agg(["count", "mean"])
        .round(2)
    )
    print(q7)
    print(
        "\nAssumption: Because the dataset's 'salad' column labels every row 'Other', "
        "items are classified as 'Salad' when 'salad' appears in the item name.\n"
    )

    # -------------------------------------------------------------------------
    # Q8: Which restaurant offers the best combination of low calories & high protein?
    # -------------------------------------------------------------------------
    print("=" * 70)
    print("Q8. Best combination of low calories and high protein")
    print("=" * 70)
    q8 = df.groupby("restaurant").agg(
        avg_calories=("calories", "mean"),
        avg_protein=("protein", "mean"),
        avg_total_fat=("total_fat", "mean"),
    )
    q8["protein_per_100_cal"] = (q8["avg_protein"] / q8["avg_calories"]) * 100
    q8["cal_per_g_protein"] = q8["avg_calories"] / q8["avg_protein"]
    q8 = q8.sort_values("protein_per_100_cal", ascending=False).round(2)
    print(q8.to_string())
    print(
        f"\nAnswer: {q8.index[0]} ({q8.iloc[0]['protein_per_100_cal']} g protein per 100 kcal; "
        f"lowest avg calories at {q8.iloc[0]['avg_calories']} kcal)\n"
    )

    # -------------------------------------------------------------------------
    # Q9: 10 least healthy food items using a Health Risk Score
    # -------------------------------------------------------------------------
    print("=" * 70)
    print("Q9. Top 10 least healthy food items (Health Risk Score, 0-100)")
    print("=" * 70)
    print(
        "Scoring Method: Equal-weight average of Min-Max normalized (0-100) "
        "calories, total_fat, sat_fat, trans_fat, cholesterol, and sodium.\n"
    )
    risk_cols = ["calories", "total_fat", "sat_fat", "trans_fat", "cholesterol", "sodium"]
    q9 = (
        df.sort_values("health_risk_score", ascending=False)[
            ["restaurant", "item", *risk_cols, "health_risk_score"]
        ]
        .head(10)
        .round(2)
    )
    print(q9.to_string(index=False))
    print()

    # -------------------------------------------------------------------------
    # Q10: Compare nutritional profiles of all restaurants & find healthiest menu
    # -------------------------------------------------------------------------
    print("=" * 70)
    print("Q10. Nutritional profiles & healthiest overall menu (0-100 score)")
    print("=" * 70)
    print(
        "Scoring Method: Restaurant means are Min-Max normalized (0-100) with "
        "negatives (calories, total_fat, sugar, sodium) inverted and positives "
        "(fiber, protein, vit_a, vit_c) direct, then averaged across available metrics.\n"
    )
    neg_cols = ["calories", "total_fat", "sugar", "sodium"]
    pos_cols = ["fiber", "protein", "vit_a", "vit_c"]
    means = df.groupby("restaurant")[neg_cols + pos_cols].mean()

    scores = pd.DataFrame(index=means.index)
    for col in neg_cols:
        scores[col] = (means[col].max() - means[col]) / (means[col].max() - means[col].min())
    for col in pos_cols:
        scores[col] = (means[col] - means[col].min()) / (means[col].max() - means[col].min())

    means["health_score"] = scores.mean(axis=1) * 100
    q10 = means.sort_values("health_score", ascending=False).round(2)
    print(q10.to_string())
    print(
        f"\nAnswer: {q10.index[0]} provides the healthiest overall menu "
        f"(Score: {q10.iloc[0]['health_score']} / 100)."
    )


if __name__ == "__main__":
    main()
