"""Create the Excel analysis workbook from the sample CSV file."""
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, DoughnutChart, Reference
from openpyxl.styles import Alignment, Font, PatternFill


PROJECT_DIR = Path(__file__).resolve().parents[1]
CSV_PATH = PROJECT_DIR / "data" / "sample_student_usage.csv"
OUTPUT_PATH = Path(__file__).resolve().parent / "student_usage_analysis.xlsx"


def main():
    with CSV_PATH.open("r", newline="", encoding="utf-8-sig") as file:
        records = list(csv.reader(file))

    workbook = Workbook()
    data_sheet = workbook.active
    data_sheet.title = "Student Data"
    dashboard = workbook.create_sheet("Dashboard")
    observations = workbook.create_sheet("Observations")

    for row in records:
        data_sheet.append(row)

    data_sheet.freeze_panes = "A2"
    data_sheet.auto_filter.ref = data_sheet.dimensions
    for column, width in {"A": 16, "B": 20, "C": 31, "D": 24, "E": 27}.items():
        data_sheet.column_dimensions[column].width = width
    for cell in data_sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="315EFB")
        cell.alignment = Alignment(horizontal="center")

    dashboard["A1"] = "Digital Technology Usage Analysis"
    dashboard["A1"].font = Font(size=16, bold=True, color="FFFFFF")
    dashboard["A1"].fill = PatternFill("solid", fgColor="203864")
    dashboard.merge_cells("A1:H1")

    dashboard["A3"] = "Metric"
    dashboard["B3"] = "Value"
    dashboard["A4"] = "Total student records"
    dashboard["B4"] = "=COUNTA('Student Data'!A2:A41)"
    dashboard["A5"] = "Average daily screen time (hours)"
    dashboard["B5"] = "=AVERAGE('Student Data'!C2:C41)"
    dashboard["A6"] = "Average internet usage (GB/day)"
    dashboard["B6"] = "=AVERAGE('Student Data'!E2:E41)"

    dashboard["D3"] = "Platform"
    dashboard["E3"] = "Students"
    platforms = sorted({row[3] for row in records[1:]})
    for index, platform in enumerate(platforms, start=4):
        dashboard.cell(index, 4, platform)
        dashboard.cell(index, 5, f'=COUNTIF(\'Student Data\'!D$2:D$41,D{index})')

    dashboard["G3"] = "Device"
    dashboard["H3"] = "Students"
    devices = sorted({row[1] for row in records[1:]})
    for index, device in enumerate(devices, start=4):
        dashboard.cell(index, 7, device)
        dashboard.cell(index, 8, f'=COUNTIF(\'Student Data\'!B$2:B$41,G{index})')

    for cell in [dashboard["A3"], dashboard["B3"], dashboard["D3"], dashboard["E3"], dashboard["G3"], dashboard["H3"]]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="315EFB")

    platform_chart = BarChart()
    platform_chart.title = "Most-used platforms"
    platform_chart.y_axis.title = "Number of students"
    platform_chart.x_axis.title = "Platform"
    platform_chart.add_data(Reference(dashboard, min_col=5, min_row=3, max_row=3 + len(platforms)), titles_from_data=True)
    platform_chart.set_categories(Reference(dashboard, min_col=4, min_row=4, max_row=3 + len(platforms)))
    platform_chart.height = 8
    platform_chart.width = 14
    dashboard.add_chart(platform_chart, "A10")

    device_chart = DoughnutChart()
    device_chart.title = "Device distribution"
    device_chart.add_data(Reference(dashboard, min_col=8, min_row=3, max_row=3 + len(devices)), titles_from_data=True)
    device_chart.set_categories(Reference(dashboard, min_col=7, min_row=4, max_row=3 + len(devices)))
    device_chart.height = 8
    device_chart.width = 12
    dashboard.add_chart(device_chart, "F10")

    observations["A1"] = "Observations from the sample data"
    observations["A1"].font = Font(size=14, bold=True, color="FFFFFF")
    observations["A1"].fill = PatternFill("solid", fgColor="203864")
    observations.merge_cells("A1:B1")
    observations["A3"] = "1. Average daily screen time"
    observations["B3"] = '=CONCAT("The average daily screen time is ",TEXT(Dashboard!B5,"0.00")," hours.")'
    observations["A4"] = "2. Most-used platform"
    observations["B4"] = '=INDEX(Dashboard!D4:D9,MATCH(MAX(Dashboard!E4:E9),Dashboard!E4:E9,0))&" is the most-used platform in this sample."'
    observations["A5"] = "3. Most common device"
    observations["B5"] = '=INDEX(Dashboard!G4:G6,MATCH(MAX(Dashboard!H4:H6),Dashboard!H4:H6,0))&" is the most common device in this sample."'

    dashboard.column_dimensions["A"].width = 34
    dashboard.column_dimensions["B"].width = 18
    for column in ("D", "G"):
        dashboard.column_dimensions[column].width = 22
    for column in ("E", "H"):
        dashboard.column_dimensions[column].width = 14
    observations.column_dimensions["A"].width = 34
    observations.column_dimensions["B"].width = 76
    for row in range(3, 6):
        observations.cell(row, 2).alignment = Alignment(wrap_text=True, vertical="top")
    observations.row_dimensions[3].height = 30
    observations.row_dimensions[4].height = 30
    observations.row_dimensions[5].height = 30

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(OUTPUT_PATH)
    print(f"Created Excel workbook: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
