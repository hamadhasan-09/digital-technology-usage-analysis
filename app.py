"""Flask dashboard for the Digital Technology Usage Analysis project."""
import csv
from pathlib import Path

from flask import Flask, jsonify, render_template

from analysis import summarize_students

app = Flask(__name__)
DATA_FILE = Path(__file__).resolve().parent / "data" / "sample_student_usage.csv"


def load_students():
    """Load the included fictional student records from CSV."""
    students = []

    with DATA_FILE.open("r", newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            students.append({
                "student_id": row["Student ID"],
                "device_type": row["Device Type"],
                "screen_time": float(row["Daily Screen Time (hours)"]),
                "platform": row["Most Used Platform"],
                "internet_usage": float(row["Internet Usage (GB/day)"]),
            })

    return students


@app.get("/api/summary")
def summary_api():
    """Return the same calculated dashboard summary as JSON."""
    return jsonify(summarize_students(load_students()))


@app.get("/")
def dashboard():
    students = load_students()
    summary = summarize_students(students)

    return render_template(
        "index.html",
        students=students,
        summary=summary,
        notice="These 20 records are fictional sample data, not responses collected from real students.",
    )


if __name__ == "__main__":
    app.run(debug=False)
