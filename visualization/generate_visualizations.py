"""
Fast Food Dataset Visualizations — 10 Questions
===============================================
Generates 10 high-resolution charts (one for each question in
`QUESTIONS/10 Questions.pdf`) using matplotlib and seaborn, saving
all PNG images into the `visualization/` folder.
"""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT_DIR / "DATASET" / "fastfood dataset.csv"
OUT_DIR = Path(__file__).resolve().parent


def setup_style() -> None:
    """Configure a clean, consistent visual theme for all charts."""
    sns.set_theme(style="whitegrid", context="notebook")
    plt.rcParams.update(
        {
            "figure.dpi": 150,
            "savefig.dpi": 300,
            "axes.titlesize": 13,
            "axes.titleweight": "bold",
            "axes.labelsize": 11,
            "xtick.labelsize": 9.5,
            "ytick.labelsize": 9.5,
        }
    )


def save_fig(fig: plt.Figure, filename: str) -> None:
    """Save figure to the visualization folder and close it."""
    out_path = OUT_DIR / filename
    fig.savefig(out_path, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Saved: {out_path.name}")


def plot_q1(df: pd.DataFrame) -> None:
    """Q1: Number of food items per restaurant."""
    counts = df["restaurant"].value_counts().sort_values(ascending=True)
    colors = ["#2563eb" if r == counts.index[-1] else "#94a3b8" for r in counts.index]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(counts.index, counts.values, color=colors)
    ax.bar_label(bars, padding=4, fontweight="bold")
    ax.set_title("Q1: Number of Food Items by Restaurant")
    ax.set_xlabel("Number of Menu Items")
    ax.set_ylabel("Restaurant")
    ax.set_xlim(0, counts.max() * 1.15)
    save_fig(fig, "q01_item_count_by_restaurant.png")


def plot_q2(df: pd.DataFrame) -> None:
    """Q2: Top 10 food items with the highest calories (including tie at #10)."""
    top = (
        df.sort_values(by=["calories", "item"], ascending=[False, True])
        .head(11)
        .iloc[::-1]
    )
    labels = [f"{row['item']} ({row['restaurant']})" for _, row in top.iterrows()]

    fig, ax = plt.subplots(figsize=(11, 6))
    bars = ax.barh(labels, top["calories"], color="#dc2626")
    ax.bar_label(bars, padding=4, fmt="%d kcal")
    ax.set_title("Q2: Top 10 Highest-Calorie Food Items (Tie at 10th: 1,220 kcal)")
    ax.set_xlabel("Calories (kcal)")
    ax.set_xlim(0, top["calories"].max() * 1.18)
    save_fig(fig, "q02_top10_highest_calories.png")


def plot_q3(df: pd.DataFrame) -> None:
    """Q3: Average calorie count of food items for each restaurant."""
    avg_cal = df.groupby("restaurant")["calories"].mean().sort_values(ascending=True)
    palette = sns.color_palette("YlOrRd", len(avg_cal))

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(avg_cal.index, avg_cal.values, color=palette)
    ax.bar_label(bars, padding=4, fmt="%.1f")
    ax.set_title("Q3: Average Calorie Count per Restaurant")
    ax.set_xlabel("Average Calories (kcal)")
    ax.set_ylabel("Restaurant")
    ax.set_xlim(0, avg_cal.max() * 1.15)
    save_fig(fig, "q03_avg_calories_by_restaurant.png")


def plot_q4(df: pd.DataFrame) -> None:
    """Q4: Average protein content by restaurant."""
    avg_prot = df.groupby("restaurant")["protein"].mean().sort_values(ascending=True)
    colors = [
        "#059669" if r == avg_prot.index[-1] else "#6ee7b7" for r in avg_prot.index
    ]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(avg_prot.index, avg_prot.values, color=colors)
    ax.bar_label(bars, padding=4, fmt="%.2f g")
    ax.set_title("Q4: Average Protein Content by Restaurant")
    ax.set_xlabel("Average Protein (g)")
    ax.set_ylabel("Restaurant")
    ax.set_xlim(0, avg_prot.max() * 1.18)
    save_fig(fig, "q04_avg_protein_by_restaurant.png")


def plot_q5(df: pd.DataFrame) -> None:
    """Q5: Highest and lowest average total fat by restaurant."""
    avg_fat = df.groupby("restaurant")["total_fat"].mean().sort_values(ascending=True)
    colors = []
    for r in avg_fat.index:
        if r == avg_fat.index[-1]:
            colors.append("#dc2626")  # Highest
        elif r == avg_fat.index[0]:
            colors.append("#16a34a")  # Lowest
        else:
            colors.append("#94a3b8")

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(avg_fat.index, avg_fat.values, color=colors)
    ax.bar_label(bars, padding=4, fmt="%.2f g")
    ax.set_title("Q5: Average Total Fat by Restaurant (Highest: Sonic, Lowest: Chick Fil-A)")
    ax.set_xlabel("Average Total Fat (g)")
    ax.set_ylabel("Restaurant")
    ax.set_xlim(0, avg_fat.max() * 1.18)
    save_fig(fig, "q05_avg_total_fat_by_restaurant.png")


def plot_q6(df: pd.DataFrame) -> None:
    """Q6: Food items with the highest sugar and their calories."""
    top_sugar = (
        df.sort_values(by=["sugar", "calories"], ascending=[False, False])
        .head(10)
        .iloc[::-1]
    )
    labels = [
        f"{row['item']} ({row['restaurant']})" for _, row in top_sugar.iterrows()
    ]

    fig, ax = plt.subplots(figsize=(11, 6))
    bars = ax.barh(labels, top_sugar["sugar"], color="#9333ea")
    for bar, (_, row) in zip(bars, top_sugar.iterrows()):
        ax.text(
            bar.get_width() + 1.2,
            bar.get_y() + bar.get_height() / 2,
            f"{int(row['sugar'])} g  ({int(row['calories'])} kcal)",
            va="center",
            fontsize=9,
            fontweight="bold",
        )
    ax.set_title("Q6: Top 10 Highest-Sugar Food Items and Their Calories")
    ax.set_xlabel("Sugar (g)")
    ax.set_xlim(0, top_sugar["sugar"].max() * 1.32)
    save_fig(fig, "q06_highest_sugar_items_calories.png")


def plot_q7(df: pd.DataFrame) -> None:
    """Q7: Salad vs Other comparison on average calories, fat, carbs, and protein."""
    df_tmp = df.copy()
    df_tmp["item_type"] = np.where(
        df_tmp["item"].str.contains("salad", case=False, na=False),
        "Salad (in item name)",
        "Other",
    )
    metrics = ["calories", "total_fat", "total_carb", "protein"]
    titles = ["Avg Calories (kcal)", "Avg Total Fat (g)", "Avg Total Carbs (g)", "Avg Protein (g)"]
    grouped = df_tmp.groupby("item_type")[metrics].mean().loc[["Salad (in item name)", "Other"]]

    fig, axes = plt.subplots(1, 4, figsize=(14, 4.5))
    for ax, col, title in zip(axes, metrics, titles):
        bars = ax.bar(grouped.index, grouped[col], color=["#16a34a", "#64748b"], width=0.55)
        ax.bar_label(bars, padding=3, fmt="%.1f")
        ax.set_title(title, fontsize=11)
        ax.set_ylim(0, grouped[col].max() * 1.22)
        ax.tick_params(axis="x", rotation=12)

    fig.suptitle(
        "Q7: Nutritional Comparison — Salad vs. Other Items\n"
        "(Note: Raw 'salad' column has all 515 rows labeled 'Other'; grouped here by 'salad' in item name)",
        fontsize=12.5,
        fontweight="bold",
        y=1.05,
    )
    fig.tight_layout()
    save_fig(fig, "q07_salad_vs_other_nutrition.png")


def plot_q8(df: pd.DataFrame) -> None:
    """Q8: Low calories vs high protein scatter plot by restaurant."""
    stats = df.groupby("restaurant").agg(
        avg_calories=("calories", "mean"),
        avg_protein=("protein", "mean"),
    )
    stats["protein_per_100_cal"] = (stats["avg_protein"] / stats["avg_calories"]) * 100

    fig, ax = plt.subplots(figsize=(9.5, 6))
    scatter = ax.scatter(
        stats["avg_calories"],
        stats["avg_protein"],
        s=stats["protein_per_100_cal"] * 45,
        c=stats["protein_per_100_cal"],
        cmap="viridis",
        alpha=0.85,
        edgecolors="black",
        linewidth=1,
    )
    cbar = fig.colorbar(scatter, ax=ax)
    cbar.set_label("Protein per 100 kcal (g)")

    for name, row in stats.iterrows():
        offset_y = 1.0 if name != "Burger King" else -1.6
        ax.annotate(
            f"{name}\n({row['protein_per_100_cal']:.2f} g/100kcal)",
            (row["avg_calories"], row["avg_protein"] + offset_y),
            ha="center",
            fontsize=8.5,
            fontweight="bold" if name == "Chick Fil-A" else "normal",
        )

    ax.set_title("Q8: Average Calories vs. Average Protein by Restaurant\n(Best Low-Calorie / High-Protein: Chick Fil-A)")
    ax.set_xlabel("Average Calories (kcal) — Lower is Better")
    ax.set_ylabel("Average Protein (g) — Higher is Better")
    ax.set_ylim(12, 46)
    save_fig(fig, "q08_low_calories_vs_high_protein.png")


def plot_q9(df: pd.DataFrame) -> None:
    """Q9: Top 10 least healthy food items by Health Risk Score."""
    risk_cols = ["calories", "total_fat", "sat_fat", "trans_fat", "cholesterol", "sodium"]
    df_risk = df.copy()
    norm_cols = []
    for col in risk_cols:
        norm_col = f"{col}_norm"
        df_risk[norm_col] = (df_risk[col] - df_risk[col].min()) / (
            df_risk[col].max() - df_risk[col].min()
        )
        norm_cols.append(norm_col)

    df_risk["risk_score"] = df_risk[norm_cols].mean(axis=1) * 100
    top10 = df_risk.sort_values("risk_score", ascending=False).head(10).iloc[::-1]
    labels = [f"{row['item']} ({row['restaurant']})" for _, row in top10.iterrows()]

    fig, ax = plt.subplots(figsize=(11, 6))
    bars = ax.barh(labels, top10["risk_score"], color="#b91c1c")
    ax.bar_label(bars, padding=4, fmt="%.2f")
    ax.set_title("Q9: Top 10 Least Healthy Food Items (Health Risk Score, 0–100)")
    ax.set_xlabel("Health Risk Score (Higher = Less Healthy)")
    ax.set_xlim(0, top10["risk_score"].max() * 1.15)
    save_fig(fig, "q09_top10_least_healthy_items.png")


def plot_q10(df: pd.DataFrame) -> None:
    """Q10: Restaurant nutritional profiles and overall Health Score ranking."""
    neg_cols = ["calories", "total_fat", "sugar", "sodium"]
    pos_cols = ["fiber", "protein", "vit_a", "vit_c"]
    means = df.groupby("restaurant")[neg_cols + pos_cols].mean()

    scores = pd.DataFrame(index=means.index)
    for col in neg_cols:
        scores[col] = (means[col].max() - means[col]) / (
            means[col].max() - means[col].min()
        )
    for col in pos_cols:
        scores[col] = (means[col] - means[col].min()) / (
            means[col].max() - means[col].min()
        )

    overall = (scores.mean(axis=1) * 100).sort_values(ascending=True)
    scores_sorted = scores.loc[overall.index[::-1]] * 100

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5.8), gridspec_kw={"width_ratios": [1, 1.3]})

    colors = ["#059669" if r == overall.index[-1] else "#64748b" for r in overall.index]
    bars = ax1.barh(overall.index, overall.values, color=colors)
    ax1.bar_label(bars, padding=4, fmt="%.2f")
    ax1.set_title("Overall Menu Health Score (0–100)")
    ax1.set_xlabel("Health Score (Higher = Healthier)")
    ax1.set_xlim(0, 80)

    sns.heatmap(
        scores_sorted,
        annot=True,
        fmt=".0f",
        cmap="RdYlGn",
        vmin=0,
        vmax=100,
        linewidths=0.5,
        ax=ax2,
        cbar_kws={"label": "Sub-score (0–100)"},
    )
    ax2.set_title("Normalized Nutrient Sub-Scores by Restaurant")
    ax2.set_ylabel("")
    ax2.tick_params(axis="x", rotation=25)

    fig.suptitle("Q10: Restaurant Nutritional Profiles & Healthiest Overall Menu (Winner: Subway)", fontsize=13, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_fig(fig, "q10_overall_health_score_ranking.png")


def main() -> None:
    setup_style()
    df = pd.read_csv(DATA_PATH)
    plot_q1(df)
    plot_q2(df)
    plot_q3(df)
    plot_q4(df)
    plot_q5(df)
    plot_q6(df)
    plot_q7(df)
    plot_q8(df)
    plot_q9(df)
    plot_q10(df)
    print("\nAll 10 visualizations generated successfully!")


if __name__ == "__main__":
    main()
