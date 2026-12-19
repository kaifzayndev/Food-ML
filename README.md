# Fast Food Nutrition Analysis (10 Questions)

Data cleaning, exploratory analysis, Excel modeling, and Python visualizations of **515 fast-food menu items** (513 unique items after deduplication) across **8 major restaurants** (`Arbys`, `Burger King`, `Chick Fil-A`, `Dairy Queen`, `Mcdonalds`, `Sonic`, `Subway`, and `Taco Bell`).

---

## Project Structure

```text
FOOD-ANALYSIS/
├── DATA-ANALYSIS/
│   ├── fastfood_analysis.py          # Python cleaning, analysis, and scoring script
│   └── build_excel_workbook.py       # Generates Fast_Food_Analysis.xlsx with formulas & charts
├── DATASET/
│   └── fastfood dataset.csv          # Raw dataset (515 rows, 17 columns)
├── QUESTIONS/
│   └── 10 Questions.pdf              # Assignment questions & instructions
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
├── Fast_Food_Analysis.xlsx           # Excel workbook (Clean_Data, live formulas, charts)
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites
- Python 3.9+
- Required packages:
  ```bash
  pip install pandas numpy matplotlib seaborn openpyxl
  ```

### Run Python Analysis
```bash
python DATA-ANALYSIS/fastfood_analysis.py
```

### Regenerate Excel Workbook (`Fast_Food_Analysis.xlsx`)
```bash
python DATA-ANALYSIS/build_excel_workbook.py
```
The workbook includes:
- **`Clean_Data`**: 513 deduplicated rows with AutoFilter, frozen headers, and 3 live Excel calculated columns (`item_type_calc`, `protein_per_100_cal`, `health_risk_score`).
- **`Restaurant_Summary`**: Pivot-style summary powered by live `COUNTIF`, `AVERAGEIF`, and Min–Max Health Score formulas, plus embedded Excel bar charts.
- **`Salad_vs_Other`**: Live `COUNTIF` / `AVERAGEIF` comparison for Q7 + embedded bar chart.
- **`Top_10_Answers`**: Sorted Top-10 tables for Q2, Q6, and Q9.

### Regenerate Visualizations
```bash
python visualization/generate_visualizations.py
```

---

## Data Cleaning & Assumptions

1. **Duplicate Removal:** Audited the raw 515 rows and found **2 exact duplicate rows** (both in Taco Bell: `Chili Cheese Burrito` and `Express Taco Salad w/ Chips`). Removing exact duplicates yields **513 unique items** so items are not double-counted (Taco Bell remains #1 with 113 unique items).
2. **Whitespace Trimming:** Stripped leading/trailing whitespace from `restaurant`, `item`, and `salad`.
3. **Missing Values:** Retained `NaN` values without zero-imputation so averages are not artificially lowered:
   - `fiber`: 12 missing | `protein`: 1 missing | `vit_a`: 214 missing | `vit_c`: 210 missing | `calcium`: 210 missing (Burger King has all 70 vitamin/calcium entries missing).
4. **Q7 `salad` Column Assumption:** In the raw dataset, all 515 rows have `salad = "Other"`. To answer Q7 meaningfully, a calculated column (`item_type`) classifies items containing `"salad"` (case-insensitive) in `item` as **Salad** (63 unique items) and all others as **Other** (450 unique items).

---

## Scoring Methods for Advanced Questions

- **Q8 (Low Calories & High Protein):** Evaluated using **Protein Density** (`protein_per_100_cal = (avg_protein / avg_calories) * 100`) alongside `cal_per_g_protein` and `avg_total_fat`. **Chick Fil-A** ranks #1 (**8.25 g protein per 100 kcal**, lowest average calories at **384.44 kcal**, and lowest average total fat at **16.15 g**).
- **Q9 (Health Risk Score, 0–100):** Each of the 6 risk nutrients (`calories`, `total_fat`, `sat_fat`, `trans_fat`, `cholesterol`, `sodium`) is Min–Max normalized to `[0, 1]` using `(x - min) / (max - min)`, then averaged with equal weights and scaled to `0–100` (higher = less healthy). *Burger King's American Brewhouse King* ranks #1 (**80.43**), followed by *McDonald's 20 piece Buttermilk Crispy Chicken Tenders* (**72.51**).
- **Q10 (Overall Menu Health Score, 0–100):** Restaurant averages across 8 nutrients are Min–Max normalized to `[0, 1]`:
  - **Negatives (lower is healthier):** `calories`, `total_fat`, `sugar`, `sodium` → `(max - x) / (max - min)`
  - **Positives (higher is healthier):** `fiber`, `protein`, `vit_a`, `vit_c` → `(x - min) / (max - min)`
  - The normalized sub-scores are averaged across available nutrients and scaled to `0–100`. **Subway** ranks #1 (**64.79 / 100**), followed by **Chick Fil-A (59.46)** and **Taco Bell (56.70)**.

---

## Visualizations Preview

| Q8: Low Calories vs High Protein | Q10: Overall Menu Health Ranking |
| :---: | :---: |
| ![Q8 Chart](visualization/q08_low_calories_vs_high_protein.png) | ![Q10 Chart](visualization/q10_overall_health_score_ranking.png) |

All 10 high-resolution charts are available in the [`visualization/`](visualization/) folder.
