# Digital Technology Usage Analysis

**ICT Semester 1 project** — a simple analysis of students' screen time, devices, digital platforms, and daily internet usage.

The project uses Python, Flask, HTML, CSS, and a small C++ console program. The dashboard is server-rendered and does not use JavaScript or Chart.js.

> The project contains 20 fictional sample records for demonstration. They are not real survey responses.

## Main features

- 20 sample student records stored in one CSV file.
- Summary cards for average screen time and internet usage.
- Four dashboard graphs: platform use, device use, screen-time ranges, and internet-usage ranges.
- A table showing all 20 sample records.
- Basic Python calculations.
- A separate C++ console program that reads the same CSV file.
- An optional Excel workbook with charts.

## Technologies

- Python 3
- Flask
- HTML and CSS
- CSV data
- C++17
- openpyxl for the optional Excel workbook

## Project structure

```text
digital-technology-usage-analysis/
├── app.py
├── analysis.py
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
├── static/
│   └── css/
│       └── style.css
├── templates/
│   └── index.html
└── tests/
    ├── test_app.py
    ├── test_analysis.py
    └── test_sample_data.py
```

## Run the dashboard

Open the project folder in VS Code and run:

```powershell
py -m pip install -r requirements.txt
py app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Run the tests

```powershell
py -m unittest discover -s tests -v
```

## Run the C++ console program

Run these commands from the project root:

```powershell
g++ -std=c++17 -Wall -Wextra .\\cpp\\usage_analysis.cpp -o .\\cpp\\usage_analysis.exe
.\\cpp\\usage_analysis.exe
```

## Create the Excel workbook

```powershell
py .\\excel\\create_workbook.py
```

The workbook is saved in `excel/student_usage_analysis.xlsx`.

## Notes

- The 20 records are fictional and are only for testing and demonstration.
- The dashboard reads its data directly from the CSV file.
- The C++ program is a separate console utility.
- The project does not require Microsoft Access, a database server, cloud storage, AI models, or JavaScript.
