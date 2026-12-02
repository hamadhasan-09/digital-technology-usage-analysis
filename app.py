"""Flask application for Digital Technology Usage Analysis."""
from flask import Flask, jsonify, render_template

from database import get_all_students, get_summary, initialize_database

app = Flask(__name__)


@app.get("/")
def dashboard():
    return render_template("index.html")


@app.get("/api/students")
def students_api():
    try:
        return jsonify(get_all_students())
    except Exception as error:
        app.logger.exception("Could not read student records")
        return jsonify({"error": str(error)}), 503


@app.get("/api/summary")
def summary_api():
    try:
        return jsonify(get_summary())
    except Exception as error:
        app.logger.exception("Could not calculate dashboard summary")
        return jsonify({"error": str(error)}), 503


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
