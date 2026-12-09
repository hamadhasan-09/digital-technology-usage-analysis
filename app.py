"""Flask dashboard for the Digital Technology Usage Analysis project."""
import csv

from flask import Flask, render_template

from analysis import summarize_students
from config import DATA_DIR
from database import get_all_students, initialize_database

app = Flask(__name__)


def load_sample_csv():
    """Load the included demonstration CSV when Access is unavailable."""
    csv_path = DATA_DIR / "sample_student_usage.csv"
    students = []

    with csv_path.open("r", newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            students.append(
                {
                    "student_id": row["Student ID"],
                    "device_type": row["Device Type"],
                    "screen_time": float(row["Daily Screen Time (hours)"]),
                    "platform": row["Most Used Platform"],
                    "internet_usage": float(row["Internet Usage (GB/day)"]),
                }
            )

    return students


def load_dashboard_data():
    """Prefer Access records and fall back to the supplied CSV sample."""
    try:
        return get_all_students(), "Microsoft Access", None
    except Exception as error:
        app.logger.warning("Access database unavailable; using CSV sample: %s", error)

    try:
        students = load_sample_csv()
        notice = (
            "Microsoft Access is not available. The dashboard is showing "
            "the included fictional CSV demonstration records."
        )
        return students, "CSV demonstration data", notice
    except Exception:
        app.logger.exception("Could not load the CSV demonstration records")
        return [], "No data", "No records could be loaded. Check the data folder."


@app.get("/")
def dashboard():
    students, data_source, notice = load_dashboard_data()
    summary = summarize_students(students)

    return render_template(
        "index.html",
        students=students,
        summary=summary,
        data_source=data_source,
        notice=notice,
    )


if __name__ == "__main__":
    try:
        initialize_database()
    except Exception as error:
        app.logger.warning("Access database initialization skipped: %s", error)

    app.run(debug=False)
