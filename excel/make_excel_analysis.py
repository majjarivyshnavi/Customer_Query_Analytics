"""Builds the Excel practice workbook: COUNTIF, COUNTIFS, filters, highlighting and a chart."""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Font, PatternFill

ROOT = Path(__file__).resolve().parent.parent
df = pd.read_csv(ROOT / "data" / "tickets.csv")
wb = Workbook()
data = wb.active; data.title = "Data"
data.append(list(df.columns))
for row in df.astype(object).where(df.notna(), None).values.tolist():
    data.append(row)
last = len(df) + 1
data.auto_filter.ref = f"A1:I{last}"; data.freeze_panes = "A2"
for letter in "ABCDEFGHI":
    data.column_dimensions[letter].width = 20
data.column_dimensions["D"].width = 42
data.conditional_formatting.add(f"A2:I{last}", FormulaRule(formula=['AND($E2="High",$F2="Pending")'], fill=PatternFill("solid", bgColor="F8CBAD")))

s = wb.create_sheet("Summary", 0)
C, F, E = (f"Data!${x}$2:${x}${last}" for x in "CFE")
s.append(["Category", "Total", "Resolved", "Pending", "Resolution %"])
for r, cat in enumerate(sorted(df.category.unique()), 2):
    s.append([cat, f"=COUNTIF({C},A{r})", f'=COUNTIFS({C},A{r},{F},"Resolved")',
              f'=COUNTIFS({C},A{r},{F},"Pending")', f"=IF(B{r}=0,0,C{r}/B{r})"])
    s[f"E{r}"].number_format = "0.0%"
end = s.max_row; t = end + 1
s.append(["Total", f"=SUM(B2:B{end})", f"=SUM(C2:C{end})", f"=SUM(D2:D{end})", f"=C{t}/B{t}"])
s[f"E{t}"].number_format = "0.0%"
s.append(["High priority", f'=COUNTIF({E},"High")'])
for cell in s[1] + s[t]:
    cell.font = Font(bold=True)
for letter in "ABCDE":
    s.column_dimensions[letter].width = 18
chart = BarChart(); chart.title = "Queries by category"
chart.add_data(Reference(s, min_col=2, min_row=1, max_row=end), titles_from_data=True)
chart.set_categories(Reference(s, min_col=1, min_row=2, max_row=end))
chart.x_axis.delete = chart.y_axis.delete = False
s.add_chart(chart, "G2")
wb.save(ROOT / "excel" / "excel_analysis.xlsx")
print("excel/excel_analysis.xlsx created")
