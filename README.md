# Digital Technology Usage Analysis

**ICT Semester 1 project** — sample-based analysis of students' screen time, devices, most-used platforms, and internet usage.

The project uses basic Python and a small C++ console program. The web dashboard is rendered by Flask with HTML and CSS only. **It does not use JavaScript or Chart.js.**

> The included 40 records are fictional demonstration data. They are not collected from real students.

## Features

- 40 sample student records in CSV format.
- Python calculations for averages, counts and percentages.
- Microsoft Access support through Python and ODBC.
- CSV fallback so the dashboard can still run when Access or its ODBC driver is unavailable.
- Flask dashboard with summary cards, CSS-based bar charts and a student data table.
- C++ console utility that reads the CSV file and calculates basic usage summaries.
- Excel workbook generator with student data, charts and observations.

## Technology

- Python 3.10 or newer
- Flask for the local web server
- HTML and CSS for the dashboard
- Microsoft Access and pyodbc for the optional Access database
- C++17 for the standalone console analysis program
- Excel workbook generated with openpyxl

## Project structure

\`\`\`text
digital-technology-usage-analysis/
├── app.py
├── analysis.py
├── config.py
├── database.py
├── sample_data.py
├── requirements.txt
├── cpp/
│   ├── README.md
│   └── usage_analysis.cpp
├── data/
│   └── sample_student_usage.csv
├── excel/
│   ├── README.md
│   └── create_workbook.py
├── scripts/
│   └── create_access_db.ps1
├── static/
│   └── css/
│       └── style.css
├── templates/
│   └── index.html
└── tests/
    ├── __init__.py
    ├── test_analysis.py
    └── test_sample_data.py
\`\`\`

## Run the Python dashboard

1. Open the project folder in VS Code.
2. Install Flask if it is not already installed:

   \`\`\`powershell
   py -m pip install Flask
   \`\`\`

3. Start the dashboard:

   \`\`\`powershell
   py app.py
   \`\`\`

4. Open \`http://127.0.0.1:5000\` in a browser.

The dashboard first tries to read records from Microsoft Access. If Access, its ODBC driver or the database file is unavailable, it automatically uses \`data/sample_student_usage.csv\`.

To use the Access database, install Microsoft Access and the matching Access ODBC driver, install the Python requirements, and create the database:

\`\`\`powershell
py -m pip install -r requirements.txt
powershell -ExecutionPolicy Bypass -File .\\scripts\\create_access_db.ps1
py app.py
\`\`\`

## Run the Python tests

The unit tests use Python's standard library and do not require a virtual environment or Microsoft Access:

\`\`\`powershell
py -m unittest discover -s tests -v
\`\`\`

## Run the C++ analysis program

The C++ utility is separate from the Flask dashboard. It reads the same CSV sample and prints record totals, averages, platform counts and device counts.

With MinGW g++:

\`\`\`powershell
g++ -std=c++17 -Wall -Wextra .\\cpp\\usage_analysis.cpp -o .\\cpp\\usage_analysis.exe
.\\cpp\\usage_analysis.exe
\`\`\`

With the Visual Studio Developer Command Prompt:

\`\`\`powershell
cl /EHsc /std:c++17 /Fe:.\cpp\usage_analysis.exe .\cpp\usage_analysis.cpp
.\cpp\usage_analysis.exe
\`\`\`

Run the program from the project root so it can find \`data/sample_student_usage.csv\`.

## Create the Excel workbook

Install the required package if needed:

\`\`\`powershell
py -m pip install openpyxl
\`\`\`

Then run:

\`\`\`powershell
py .\\excel\\create_workbook.py
\`\`\`

The workbook is saved as \`excel/student_usage_analysis.xlsx\`.

## API and database notes

The dashboard is server-rendered. Python loads the records and calculates the summary before Flask sends the finished HTML page to the browser. There are no browser-side scripts or JavaScript APIs.

The Access database contains the \`StudentUsage\` table. The included setup script creates the blank database; the Python application creates the table and inserts the 40 demonstration rows when the table is empty.

## Project limitations

- The 40 included records are fictional sample data.
- The Access integration needs Microsoft Access and a matching ODBC driver.
- The dashboard needs Flask. The Excel generator needs openpyxl.
- The C++ analysis program is a separate console utility; it does not need to run for the Python dashboard to work.
- The project does not use cloud storage, AI models or personal student information.
