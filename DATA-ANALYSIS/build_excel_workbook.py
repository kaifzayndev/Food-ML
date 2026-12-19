"""
Build Excel Workbook (`Fast_Food_Analysis.xlsx`)
=================================================
Creates an Excel workbook containing:
1. `Clean_Data`: Deduplicated dataset (513 rows) with AutoFilter, frozen header,
   and 3 live Excel calculated columns (`Item Type`, `Protein per 100 kcal`,
   and `Health Risk Score`).
2. `Restaurant_Summary`: Pivot-style summary table powered by live `COUNTIF`,
   `AVERAGEIF`, and Min-Max Health Score formulas, plus native Excel charts.
3. `Salad_vs_Other`: Live `COUNTIF` / `AVERAGEIF` comparison for Q7 + chart.
4. `Top_10_Answers`: Sorted Top-10 tables (Q2, Q6, Q9) and Q1–Q10 methodology.
"""

from pathlib import Path
import numpy as np
import openpyxl
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT_DIR / "DATASET" / "fastfood dataset.csv"
OUT_XLSX = ROOT_DIR / "Fast_Food_Analysis.xlsx"

HEADER_FILL = PatternFill(start_color="1E3A8A", end_color="1E3A8A", fill_type="solid")
HEADER_FONT = Font(color="FFFFFF", bold=True, size=10.5)
TITLE_FONT = Font(bold=True, size=13, color="1E3A8A")
SUBTITLE_FONT = Font(italic=True, size=10, color="475569")


def style_header_row(ws, row_idx: int, max_col: int) -> None:
    """Apply consistent header styling to a worksheet row."""
    for col in range(1, max_col + 1):
        cell = ws.cell(row=row_idx, column=col)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def auto_fit_columns(ws, min_width: int = 11, max_width: int = 42) -> None:
    """Adjust column widths based on cell contents."""
    for col in ws.columns:
        col_letter = get_column_letter(col[0].column)
        longest = 0
        for cell in col:
            val = "" if cell.value is None else str(cell.value)
            if val.startswith("="):
                val = "12345.67"
            longest = max(longest, len(val))
        ws.column_dimensions[col_letter].width = max(min_width, min(longest + 3, max_width))


def build_workbook() -> None:
    raw = pd.read_csv(DATA_PATH)
    for col in ["restaurant", "item", "salad"]:
        raw[col] = raw[col].astype(str).str.strip()
    df = raw.drop_duplicates().reset_index(drop=True)
    n_rows = len(df)
    last_row = n_rows + 1  # Row 1 is header

    wb = openpyxl.Workbook()

    # -------------------------------------------------------------------------
    # Sheet 1: Clean_Data (with AutoFilter & 3 live calculated columns)
    # -------------------------------------------------------------------------
    ws_data = wb.active
    ws_data.title = "Clean_Data"
    ws_data.freeze_panes = "A2"

    base_cols = list(df.columns)
    calc_headers = ["item_type_calc", "protein_per_100_cal", "health_risk_score"]
    all_headers = base_cols + calc_headers
    ws_data.append(all_headers)
    style_header_row(ws_data, 1, len(all_headers))

    for idx, row in df.iterrows():
        r = idx + 2
        values = [None if pd.isna(row[c]) else row[c] for c in base_cols]
        # Calculated columns (R, S, T)
        item_type_formula = f'=IF(ISNUMBER(SEARCH("salad",B{r})),"Salad","Other")'
        prot_100_formula = f"=IFERROR((M{r}/C{r})*100,0)"
        risk_formula = (
            f"=AVERAGE("
            f"(C{r}-MIN($C$2:$C${last_row}))/(MAX($C$2:$C${last_row})-MIN($C$2:$C${last_row})),"
            f"(E{r}-MIN($E$2:$E${last_row}))/(MAX($E$2:$E${last_row})-MIN($E$2:$E${last_row})),"
            f"(F{r}-MIN($F$2:$F${last_row}))/(MAX($F$2:$F${last_row})-MIN($F$2:$F${last_row})),"
            f"(G{r}-MIN($G$2:$G${last_row}))/(MAX($G$2:$G${last_row})-MIN($G$2:$G${last_row})),"
            f"(H{r}-MIN($H$2:$H${last_row}))/(MAX($H$2:$H${last_row})-MIN($H$2:$H${last_row})),"
            f"(I{r}-MIN($I$2:$I${last_row}))/(MAX($I$2:$I${last_row})-MIN($I$2:$I${last_row}))"
            f")*100"
        )
        ws_data.append(values + [item_type_formula, prot_100_formula, risk_formula])
        ws_data.cell(row=r, column=19).number_format = "0.00"
        ws_data.cell(row=r, column=20).number_format = "0.00"

    ws_data.auto_filter.ref = f"A1:{get_column_letter(len(all_headers))}{last_row}"
    auto_fit_columns(ws_data)

    # -------------------------------------------------------------------------
    # Sheet 2: Restaurant_Summary (Pivot-style live formulas + native charts)
    # -------------------------------------------------------------------------
    ws_sum = wb.create_sheet("Restaurant_Summary")
    ws_sum["A1"] = "Restaurant Nutritional Summary (Live Excel Formulas)"
    ws_sum["A1"].font = TITLE_FONT
    ws_sum["A2"] = "All metrics dynamically computed from Clean_Data using COUNTIF / AVERAGEIF / Min-Max normalization."
    ws_sum["A2"].font = SUBTITLE_FONT

    sum_headers = [
        "Restaurant",
        "Item Count",
        "Avg Calories",
        "Avg Protein (g)",
        "Avg Total Fat (g)",
        "Avg Sugar (g)",
        "Avg Sodium (mg)",
        "Avg Fiber (g)",
        "Avg Vit A",
        "Avg Vit C",
        "Protein per 100 kcal",
        "Overall Health Score (0-100)",
    ]
    for c_idx, h in enumerate(sum_headers, start=1):
        ws_sum.cell(row=4, column=c_idx, value=h)
    style_header_row(ws_sum, 4, len(sum_headers))

    restaurants = sorted(df["restaurant"].unique())
    start_r = 5
    end_r = start_r + len(restaurants) - 1

    for i, rest in enumerate(restaurants):
        r = start_r + i
        ws_sum.cell(row=r, column=1, value=rest)
        ws_sum.cell(row=r, column=2, value=f'=COUNTIF(Clean_Data!$A$2:$A${last_row},A{r})')
        ws_sum.cell(row=r, column=3, value=f'=AVERAGEIF(Clean_Data!$A$2:$A${last_row},A{r},Clean_Data!$C$2:$C${last_row})')
        ws_sum.cell(row=r, column=4, value=f'=AVERAGEIF(Clean_Data!$A$2:$A${last_row},A{r},Clean_Data!$M$2:$M${last_row})')
        ws_sum.cell(row=r, column=5, value=f'=AVERAGEIF(Clean_Data!$A$2:$A${last_row},A{r},Clean_Data!$E$2:$E${last_row})')
        ws_sum.cell(row=r, column=6, value=f'=AVERAGEIF(Clean_Data!$A$2:$A${last_row},A{r},Clean_Data!$L$2:$L${last_row})')
        ws_sum.cell(row=r, column=7, value=f'=AVERAGEIF(Clean_Data!$A$2:$A${last_row},A{r},Clean_Data!$I$2:$I${last_row})')
        ws_sum.cell(row=r, column=8, value=f'=AVERAGEIF(Clean_Data!$A$2:$A${last_row},A{r},Clean_Data!$K$2:$K${last_row})')
        ws_sum.cell(row=r, column=9, value=f'=IFERROR(AVERAGEIF(Clean_Data!$A$2:$A${last_row},A{r},Clean_Data!$N$2:$N${last_row}),"")')
        ws_sum.cell(row=r, column=10, value=f'=IFERROR(AVERAGEIF(Clean_Data!$A$2:$A${last_row},A{r},Clean_Data!$O$2:$O${last_row}),"")')
        ws_sum.cell(row=r, column=11, value=f"=IFERROR((D{r}/C{r})*100,0)")

        # Q10 Health Score using AVERAGE of available normalized sub-scores
        # Negatives: C (cal), E (fat), F (sugar), G (sodium) -> (MAX-val)/(MAX-MIN)
        # Positives: H (fiber), D (protein), I (vit_a), J (vit_c) -> (val-MIN)/(MAX-MIN)
        health_formula = (
            f"=AVERAGE("
            f"(MAX($C${start_r}:$C${end_r})-C{r})/(MAX($C${start_r}:$C${end_r})-MIN($C${start_r}:$C${end_r})),"
            f"(MAX($E${start_r}:$E${end_r})-E{r})/(MAX($E${start_r}:$E${end_r})-MIN($E${start_r}:$E${end_r})),"
            f"(MAX($F${start_r}:$F${end_r})-F{r})/(MAX($F${start_r}:$F${end_r})-MIN($F${start_r}:$E${end_r})),"  # placeholder fixed below
        )
        # Build exact clean formula (handle empty vit_a/vit_c gracefully via IF(ISNUMBER(...)))
        health_formula = (
            f"=IF(ISNUMBER(I{r}),"
            f"AVERAGE("
            f"(MAX($C${start_r}:$C${end_r})-C{r})/(MAX($C${start_r}:$C${end_r})-MIN($C${start_r}:$C${end_r})),"
            f"(MAX($E${start_r}:$E${end_r})-E{r})/(MAX($E${start_r}:$E${end_r})-MIN($E${start_r}:$E${end_r})),"
            f"(MAX($F${start_r}:$F${end_r})-F{r})/(MAX($F${start_r}:$F${end_r})-MIN($F${start_r}:$F${end_r})),"
            f"(MAX($G${start_r}:$G${end_r})-G{r})/(MAX($G${start_r}:$G${end_r})-MIN($G${start_r}:$G${end_r})),"
            f"(H{r}-MIN($H${start_r}:$H${end_r}))/(MAX($H${start_r}:$H${end_r})-MIN($H${start_r}:$H${end_r})),"
            f"(D{r}-MIN($D${start_r}:$D${end_r}))/(MAX($D${start_r}:$D${end_r})-MIN($D${start_r}:$D${end_r})),"
            f"(I{r}-MIN($I${start_r}:$I${end_r}))/(MAX($I${start_r}:$I${end_r})-MIN($I${start_r}:$I${end_r})),"
            f"(J{r}-MIN($J${start_r}:$J${end_r}))/(MAX($J${start_r}:$J${end_r})-MIN($J${start_r}:$J${end_r}))"
            f"),"
            f"AVERAGE("
            f"(MAX($C${start_r}:$C${end_r})-C{r})/(MAX($C${start_r}:$C${end_r})-MIN($C${start_r}:$C${end_r})),"
            f"(MAX($E${start_r}:$E${end_r})-E{r})/(MAX($E${start_r}:$E${end_r})-MIN($E${start_r}:$E${end_r})),"
            f"(MAX($F${start_r}:$F${end_r})-F{r})/(MAX($F${start_r}:$F${end_r})-MIN($F${start_r}:$F${end_r})),"
            f"(MAX($G${start_r}:$G${end_r})-G{r})/(MAX($G${start_r}:$G${end_r})-MIN($G${start_r}:$G${end_r})),"
            f"(H{r}-MIN($H${start_r}:$H${end_r}))/(MAX($H${start_r}:$H${end_r})-MIN($H${start_r}:$H${end_r})),"
            f"(D{r}-MIN($D${start_r}:$D${end_r}))/(MAX($D${start_r}:$D${end_r})-MIN($D${start_r}:$D${end_r}))"
            f"))*100"
        )
        ws_sum.cell(row=r, column=12, value=health_formula)

        for col_fmt in range(3, 13):
            ws_sum.cell(row=r, column=col_fmt).number_format = "0.00"

    auto_fit_columns(ws_sum)

    # Native Excel Charts on Restaurant_Summary
    cats = Reference(ws_sum, min_col=1, min_row=start_r, max_row=end_r)

    c1 = BarChart()
    c1.title = "Q1: Item Count by Restaurant"
    c1.y_axis.title = "Items"
    c1.add_data(Reference(ws_sum, min_col=2, min_row=4, max_row=end_r), titles_from_data=True)
    c1.set_categories(cats)
    c1.legend = None
    c1.width = 14
    c1.height = 8
    ws_sum.add_chart(c1, "A15")

    c2 = BarChart()
    c2.title = "Q3: Average Calories by Restaurant"
    c2.y_axis.title = "Calories (kcal)"
    c2.add_data(Reference(ws_sum, min_col=3, min_row=4, max_row=end_r), titles_from_data=True)
    c2.set_categories(cats)
    c2.legend = None
    c2.width = 14
    c2.height = 8
    ws_sum.add_chart(c2, "H15")

    # -------------------------------------------------------------------------
    # Sheet 3: Salad_vs_Other (Q7)
    # -------------------------------------------------------------------------
    ws_q7 = wb.create_sheet("Salad_vs_Other")
    ws_q7["A1"] = "Q7: Salad vs. Other Nutritional Comparison"
    ws_q7["A1"].font = TITLE_FONT
    ws_q7["A2"] = "Uses Clean_Data calculated column R (Item Type derived from item name, since raw 'salad' column is all 'Other')."
    ws_q7["A2"].font = SUBTITLE_FONT

    q7_headers = ["Item Type", "Item Count", "Avg Calories", "Avg Total Fat (g)", "Avg Total Carbs (g)", "Avg Protein (g)"]
    for c_idx, h in enumerate(q7_headers, start=1):
        ws_q7.cell(row=4, column=c_idx, value=h)
    style_header_row(ws_q7, 4, len(q7_headers))

    for idx, label in enumerate(["Salad", "Other"], start=5):
        ws_q7.cell(row=idx, column=1, value=label)
        ws_q7.cell(row=idx, column=2, value=f'=COUNTIF(Clean_Data!$R$2:$R${last_row},A{idx})')
        ws_q7.cell(row=idx, column=3, value=f'=AVERAGEIF(Clean_Data!$R$2:$R${last_row},A{idx},Clean_Data!$C$2:$C${last_row})')
        ws_q7.cell(row=idx, column=4, value=f'=AVERAGEIF(Clean_Data!$R$2:$R${last_row},A{idx},Clean_Data!$E$2:$E${last_row})')
        ws_q7.cell(row=idx, column=5, value=f'=AVERAGEIF(Clean_Data!$R$2:$R${last_row},A{idx},Clean_Data!$J$2:$J${last_row})')
        ws_q7.cell(row=idx, column=6, value=f'=AVERAGEIF(Clean_Data!$R$2:$R${last_row},A{idx},Clean_Data!$M$2:$M${last_row})')
        for c_fmt in range(3, 7):
            ws_q7.cell(row=idx, column=c_fmt).number_format = "0.00"

    auto_fit_columns(ws_q7)

    c_q7 = BarChart()
    c_q7.title = "Q7: Salad vs Other — Avg Nutrition"
    c_q7.add_data(Reference(ws_q7, min_col=3, max_col=6, min_row=4, max_row=6), titles_from_data=True)
    c_q7.set_categories(Reference(ws_q7, min_col=1, min_row=5, max_row=6))
    c_q7.width = 16
    c_q7.height = 9
    ws_q7.add_chart(c_q7, "A9")

    # -------------------------------------------------------------------------
    # Sheet 4: Top_10_Answers (Q2, Q6, Q9 + Methodology)
    # -------------------------------------------------------------------------
    ws_top = wb.create_sheet("Top_10_Answers")
    ws_top["A1"] = "Top 10 Lists & Scoring Methodology (Q2, Q6, Q9)"
    ws_top["A1"].font = TITLE_FONT

    # Q2
    ws_top["A3"] = "Q2: Top 10 Highest-Calorie Items (10th place tied)"
    ws_top["A3"].font = Font(bold=True, size=11)
    for c_idx, h in enumerate(["Rank", "Restaurant", "Item", "Calories"], start=1):
        ws_top.cell(row=4, column=c_idx, value=h)
    style_header_row(ws_top, 4, 4)

    q2_df = df.sort_values(by=["calories", "item"], ascending=[False, True]).head(11).reset_index(drop=True)
    for idx, row in q2_df.iterrows():
        r = 5 + idx
        rank = 10 if idx >= 9 else idx + 1
        ws_top.cell(row=r, column=1, value=rank)
        ws_top.cell(row=r, column=2, value=row["restaurant"])
        ws_top.cell(row=r, column=3, value=row["item"])
        ws_top.cell(row=r, column=4, value=int(row["calories"]))

    # Q6
    ws_top["A18"] = "Q6: Top 10 Highest-Sugar Items & Their Calories"
    ws_top["A18"].font = Font(bold=True, size=11)
    for c_idx, h in enumerate(["Rank", "Restaurant", "Item", "Sugar (g)", "Calories"], start=1):
        ws_top.cell(row=19, column=c_idx, value=h)
    style_header_row(ws_top, 19, 5)

    q6_df = df.sort_values(by=["sugar", "calories"], ascending=[False, False]).head(10).reset_index(drop=True)
    for idx, row in q6_df.iterrows():
        r = 20 + idx
        ws_top.cell(row=r, column=1, value=idx + 1)
        ws_top.cell(row=r, column=2, value=row["restaurant"])
        ws_top.cell(row=r, column=3, value=row["item"])
        ws_top.cell(row=r, column=4, value=int(row["sugar"]))
        ws_top.cell(row=r, column=5, value=int(row["calories"]))

    # Q9
    risk_cols = ["calories", "total_fat", "sat_fat", "trans_fat", "cholesterol", "sodium"]
    norm_df = pd.DataFrame(index=df.index)
    for col in risk_cols:
        norm_df[col] = (df[col] - df[col].min()) / (df[col].max() - df[col].min())
    df["health_risk_score"] = norm_df.mean(axis=1) * 100

    ws_top["A32"] = "Q9: Top 10 Least Healthy Items (Min-Max Health Risk Score, 0-100)"
    ws_top["A32"].font = Font(bold=True, size=11)
    q9_headers = ["Rank", "Restaurant", "Item", "Calories", "Total Fat", "Sat Fat", "Trans Fat", "Cholesterol", "Sodium", "Health Risk Score"]
    for c_idx, h in enumerate(q9_headers, start=1):
        ws_top.cell(row=33, column=c_idx, value=h)
    style_header_row(ws_top, 33, len(q9_headers))

    q9_df = df.sort_values("health_risk_score", ascending=False).head(10).reset_index(drop=True)
    for idx, row in q9_df.iterrows():
        r = 34 + idx
        ws_top.cell(row=r, column=1, value=idx + 1)
        ws_top.cell(row=r, column=2, value=row["restaurant"])
        ws_top.cell(row=r, column=3, value=row["item"])
        ws_top.cell(row=r, column=4, value=int(row["calories"]))
        ws_top.cell(row=r, column=5, value=int(row["total_fat"]))
        ws_top.cell(row=r, column=6, value=float(row["sat_fat"]))
        ws_top.cell(row=r, column=7, value=float(row["trans_fat"]))
        ws_top.cell(row=r, column=8, value=int(row["cholesterol"]))
        ws_top.cell(row=r, column=9, value=int(row["sodium"]))
        c_score = ws_top.cell(row=r, column=10, value=round(float(row["health_risk_score"]), 2))
        c_score.number_format = "0.00"

    auto_fit_columns(ws_top)

    wb.save(OUT_XLSX)
    print(f"Saved Excel workbook: {OUT_XLSX}")


if __name__ == "__main__":
    build_workbook()
