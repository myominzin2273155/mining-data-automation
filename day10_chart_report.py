import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import BarChart, Reference

# ၁။ သန့်စင်ပြီးသား Master ဖိုင်ကို ဖတ်ယူခြင်း
df = pd.read_excel("Master_Clean_Report.xlsx")

output_file = "Final_Mining_Report_Day10.xlsx"
df.to_excel(output_file, index=False)

# ၂။ openpyxl ဖြင့် Excel ဖိုင်ကို ပြန်ဖွင့်ခြင်း
wb = load_workbook(output_file)
ws = wb.active
ws.title = "Mining Report"

# Header ပုံဖော်ခြင်း
header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
header_font = Font(color="FFFFFF", bold=True, size=11)

for cell in ws[1]:
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal="center", vertical="center")

# ၃။ အောက်ဆုံးတွင် Total Row ထည့်သွင်းခြင်း
last_row = ws.max_row
total_row = last_row + 1
ws[f"A{total_row}"] = "Total"

tons_col_idx = None  # Chart ဆွဲရန် Column နံပါတ် မှတ်ထားမည်

for cell in ws[1]:
    if cell.value == "Output_Tons":
        tons_col = cell.column_letter
        tons_col_idx = cell.column  # ဥပမာ D ဆိုလျှင် 4
        sum_cell = ws[f"{tons_col}{total_row}"]
        sum_cell.value = f"=SUM({tons_col}2:{tons_col}{last_row})"
        sum_cell.number_format = "#,##0.00"

total_fill = PatternFill(start_color="D9E1F2", end_color="D9E1F2", fill_type="solid")
total_font = Font(bold=True, size=11)

for cell in ws[total_row]:
    cell.fill = total_fill
    cell.font = total_font

# ၄။ ဇယားတစ်ခုလုံးကို မျဉ်းလိုင်း (Thin Border) များ ထည့်သွင်းခြင်း
thin_side = Side(border_style="thin", color="808080")
cell_border = Border(top=thin_side, bottom=thin_side, left=thin_side, right=thin_side)

for row in ws.iter_rows(min_row=1, max_row=total_row, min_col=1, max_col=ws.max_column):
    for cell in row:
        cell.border = cell_border

# ၅။ Bar Chart ဆွဲထည့်ခြင်း (Output_Tons ကော်လံ တွေ့ရှိမှ ဆွဲမည်)
if tons_col_idx is not None:
    chart = BarChart()
    chart.type = "col"
    chart.title = "Mining Output Comparison (Tons)"
    chart.y_axis.title = "Output (Tons)"
    chart.x_axis.title = "Category / Site"
    chart.legend = None

    # Data (Total Row မပါဘဲ Row 1 မှ last_row အထိသာ ယူမည်)
    data = Reference(ws, min_col=tons_col_idx, min_row=1, max_row=last_row)
    # X-Axis အမည်များ (Column A ၏ Row 2 မှ last_row အထိ)
    categories = Reference(ws, min_col=1, min_row=2, max_row=last_row)

    chart.add_data(data, titles_from_data=True)
    chart.set_categories(categories)

    # ဇယား၏ ညာဘက်ဘေး ၂ ကော်လံအကွာ (Row 2) တွင် Chart နေရာချခြင်း
    chart_col_letter = ws.cell(row=1, column=ws.max_column + 2).column_letter
    ws.add_chart(chart, f"{chart_col_letter}2")

# ၆။ Column အကျယ်များကို အလိုအလျောက် ညှိခြင်း
for col in ws.columns:
    max_length = 0
    col_letter = col[0].column_letter
    for cell in col:
        val_str = str(cell.value or "")
        if len(val_str) > max_length:
            max_length = len(val_str)
    ws.column_dimensions[col_letter].width = max_length + 4

wb.save(output_file)
print(f"Day 10 ပြီးစီးပါပြီ။ '{output_file}' ကို ဖွင့်ကြည့်နိုင်ပါပြီ။")