"""Microsoft Access database connection and record queries."""

from config import ACCESS_DB_PATH, ACCESS_DRIVER, TABLE_NAME
from sample_data import STUDENT_RECORDS


def get_connection():
    """Open a connection to the project's Microsoft Access database."""
    try:
        import pyodbc
    except ImportError as error:
        raise RuntimeError(
            "pyodbc is not installed. Install it to connect to Microsoft Access."
        ) from error

    if not ACCESS_DB_PATH.exists():
        raise FileNotFoundError(
            f"Access database not found: {ACCESS_DB_PATH}. "
            "Run scripts/create_access_db.ps1 first."
        )

    connection_string = (
        f"DRIVER={{{ACCESS_DRIVER}}};"
        f"DBQ={ACCESS_DB_PATH};"
    )
    return pyodbc.connect(connection_string)


def initialize_database():
    """Create the table and insert 40 demonstration rows when it is empty."""
    connection = get_connection()
    cursor = connection.cursor()

    try:
        existing_table = cursor.tables(table=TABLE_NAME, tableType="TABLE").fetchone()

        if existing_table is None:
            cursor.execute(
                f"""CREATE TABLE {TABLE_NAME} (
                    ID COUNTER PRIMARY KEY,
                    StudentID TEXT(20) NOT NULL,
                    DeviceType TEXT(30),
                    DailyScreenTime DOUBLE,
                    MostUsedPlatform TEXT(50),
                    InternetUsageGB DOUBLE
                )"""
            )
            connection.commit()

        cursor.execute(f"SELECT COUNT(*) FROM {TABLE_NAME}")
        record_count = cursor.fetchone()[0]

        if record_count == 0:
            cursor.executemany(
                f"""INSERT INTO {TABLE_NAME}
                    (StudentID, DeviceType, DailyScreenTime, MostUsedPlatform, InternetUsageGB)
                    VALUES (?, ?, ?, ?, ?)""",
                STUDENT_RECORDS,
            )
            connection.commit()
    finally:
        cursor.close()
        connection.close()


def get_all_students():
    """Return all student records as simple dictionaries."""
    connection = get_connection()
    cursor = connection.cursor()

    try:
        cursor.execute(
            f"""SELECT StudentID, DeviceType, DailyScreenTime,
                       MostUsedPlatform, InternetUsageGB
                FROM {TABLE_NAME}
                ORDER BY StudentID"""
        )
        rows = cursor.fetchall()
    finally:
        cursor.close()
        connection.close()

    return [
        {
            "student_id": row[0],
            "device_type": row[1],
            "screen_time": float(row[2] or 0),
            "platform": row[3],
            "internet_usage": float(row[4] or 0),
        }
        for row in rows
    ]
