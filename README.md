# Digital Technology Usage Analysis

**ICT Semester 1 project** — sample-based analysis of students' screen time, devices, most-used platforms, and internet usage.

The project follows the submitted proposal:

- Microsoft Access stores 30–50 sample student records.
- Python and Flask read the Access database and provide API endpoints.
- A web dashboard shows summary cards, a data table, and charts.
- Excel is used to calculate averages and percentages, make charts, and record observations.

> The included 40 records are fictional demonstration data. They are not collected from real students.

## Implemented

- 40 sample records in CSV format.
- Microsoft Access connection using `pyodbc`.
- Automatic table creation and sample-data insertion when the database is empty.
- Flask API endpoints: `/api/summary` and `/api/students`.
- Responsive web dashboard with three summary metrics, a platform chart, a device chart, and a student data table.
- Excel workbook generator that creates a workbook with data, dashboard charts, and three observations.

## Still to do

- Test the Access connection on the target Windows computer with Microsoft Access and the Access ODBC driver installed.
- Replace or supplement the fictional records with approved collected sample data.
- Prepare the final Word report and PowerPoint presentation.
- Capture screenshots of the running dashboard for the report.

## Requirements

- Windows 10 or 11
- Python 3.10 or newer
- Microsoft Access (used by the included database-creation script)
- Microsoft Access ODBC driver matching the installed Python architecture
- Python packages listed in `requirements.txt`

## Setup on Windows

1. Download or clone this project and open its folder in VS Code.
2. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the required packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Create the blank Access database (Microsoft Access must be installed):

   ```powershell
   powershell -ExecutionPolicy Bypass -File .\scripts\create_access_db.ps1
   ```

5. Start the application:

   ```powershell
   python app.py
   ```

6. Open `http://127.0.0.1:5000` in your browser.

On the first run, the app creates the `StudentUsage` table and inserts 40 sample records if the table is empty.

## Create the Excel workbook

From the project folder, run:

```powershell
python .\excel\create_workbook.py
```

The workbook is saved as `excel/student_usage_analysis.xlsx`.

## Project structure

```text
digital-technology-usage-analysis/
├── app.py
├── config.py
├── database.py
├── sample_data.py
├── requirements.txt
├── data/
│   └── sample_student_usage.csv
├── excel/
│   ├── README.md
│   └── create_workbook.py
├── scripts/
│   └── create_access_db.ps1
├── static/
│   ├── css/style.css
│   └── js/dashboard.js
├── templates/index.html
└── tests/
    └── test_sample_data.py
```

## API endpoints

- `GET /api/summary` — record count, average screen time, average internet usage, platform counts, and device counts.
- `GET /api/students` — student usage records for the dashboard table.

## Notes

- The Access database file is generated locally and is intentionally excluded from Git because it is a binary data file.
- Chart.js is loaded from a CDN, so the dashboard needs an internet connection to display charts.
- Keep the sample dataset clearly labelled as sample data in the project report.
