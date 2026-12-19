# Fast Food Nutrition Analysis (10 Questions)

Exploratory data analysis and visualization of **515 fast-food menu items** across **8 major restaurants** (`Arbys`, `Burger King`, `Chick Fil-A`, `Dairy Queen`, `Mcdonalds`, `Sonic`, `Subway`, and `Taco Bell`) to answer 10 analytical and health-scoring questions.

---

## Project Structure

```text
FOOD-ANALYSIS/
├── DATA-ANALYSIS/
│   └── fastfood_analysis.py          # Python script computing all 10 answers
├── DATASET/
│   └── fastfood dataset.csv          # Source dataset (515 rows, 17 columns)
├── QUESTIONS/
│   └── 10 Questions.pdf              # Assignment questions
├── visualization/
│   ├── generate_visualizations.py    # Matplotlib + Seaborn script for all 10 charts
│   ├── q01_item_count_by_restaurant.png
│   ├── q02_top10_highest_calories.png
│   ├── q03_avg_calories_by_restaurant.png
│   ├── q04_avg_protein_by_restaurant.png
│   ├── q05_avg_total_fat_by_restaurant.png
│   ├── q06_highest_sugar_items_calories.png
│   ├── q07_salad_vs_other_nutrition.png
│   ├── q08_low_calories_vs_high_protein.png
│   ├── q09_top10_least_healthy_items.png
│   └── q10_overall_health_score_ranking.png
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites
- Python 3.9+
- Required packages:
  ```bash
  pip install pandas numpy matplotlib seaborn
  ```

### Run the Analysis
```bash
python DATA-ANALYSIS/fastfood_analysis.py
```

### Regenerate All Visualizations
```bash
python visualization/generate_visualizations.py
```

---

## Summary of Findings (10 Questions)

1. **Highest Number of Food Items:** **Taco Bell** leads with **115 items** (followed by Subway with 96 and Burger King with 70).
2. **Top 10 Highest-Calorie Items:** Led by **McDonald's 20 piece Buttermilk Crispy Chicken Tenders** (**2,430 kcal**), **40 piece Chicken McNuggets** (**1,770 kcal**), and **10 piece Sweet N' Spicy Honey BBQ Glazed Tenders** (**1,600 kcal**). *(10th place is tied at 1,220 kcal between Burger King's Farmhouse King and Sonic's Super Sonic Double Cheeseburger W/ Mayo.)*
3. **Average Calorie Count by Restaurant:** Highest at **McDonald's** (**640.35 kcal**) and **Sonic** (**631.70 kcal**); lowest at **Chick Fil-A** (**384.44 kcal**).
4. **Highest Average Protein:** **McDonald's** averages the highest protein at **40.30 g** per item (followed by Chick Fil-A at **31.70 g**).
5. **Highest & Lowest Average Total Fat:** **Sonic** has the highest (**37.64 g**), while **Chick Fil-A** has the lowest (**16.15 g**).
6. **Highest Sugar Items & Their Calories:** Led by **McDonald's 10 piece Sweet N' Spicy Honey BBQ Glazed Tenders** (**87 g sugar**, **1,600 kcal**) and **6 piece** (**52 g sugar**, **960 kcal**).
7. **Salad vs. Other Items:** In the raw `salad` column, all 515 rows are labeled `Other`. Grouping by `"salad"` in the item name (64 items vs. 451 others) shows salads average **367.81 kcal**, **20.55 g fat**, **23.97 g carbs**, and **22.91 g protein**, compared to **554.06 kcal**, **27.45 g fat**, **48.74 g carbs**, and **28.60 g protein** for other items.
8. **Best Low-Calorie & High-Protein Combination:** **Chick Fil-A** delivers **8.25 g of protein per 100 kcal** with the lowest average calories (**384.44 kcal**) and **31.70 g** average protein.
9. **Top 10 Least Healthy Items (Health Risk Score, 0–100):** Using Min–Max normalization across `calories`, `total_fat`, `sat_fat`, `trans_fat`, `cholesterol`, and `sodium`, the top risk items are **Burger King's American Brewhouse King** (**80.43**) and **McDonald's 20 piece Buttermilk Crispy Chicken Tenders** (**72.51**).
10. **Healthiest Overall Menu (0–100 Health Score):** Using normalized restaurant averages (minimizing `calories`, `total_fat`, `sugar`, `sodium`; maximizing `fiber`, `protein`, `vit_a`, `vit_c`), **Subway** ranks **#1 (64.81 / 100)**, followed by **Chick Fil-A (59.50)** and **Taco Bell (56.69)**.

---

## Visualizations Preview

| Q8: Low Calories vs High Protein | Q10: Overall Menu Health Ranking |
| :---: | :---: |
| ![Q8 Chart](visualization/q08_low_calories_vs_high_protein.png) | ![Q10 Chart](visualization/q10_overall_health_score_ranking.png) |

All 10 high-resolution charts are available in the [`visualization/`](visualization/) folder.
