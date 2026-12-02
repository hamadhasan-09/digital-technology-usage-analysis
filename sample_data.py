"""Synthetic sample records for the ICT Semester 1 project.

These are demonstration records, not real student information.
"""

STUDENT_RECORDS = [
    ("STU001", "Smartphone", 5.2, "YouTube", 2.4),
    ("STU002", "Laptop", 4.1, "WhatsApp", 1.8),
    ("STU003", "Smartphone", 6.3, "Instagram", 3.1),
    ("STU004", "Smartphone", 7.1, "TikTok", 3.8),
    ("STU005", "Laptop", 3.7, "YouTube", 1.5),
    ("STU006", "Tablet", 2.8, "WhatsApp", 1.0),
    ("STU007", "Smartphone", 5.8, "Instagram", 2.9),
    ("STU008", "Smartphone", 6.7, "YouTube", 3.4),
    ("STU009", "Laptop", 4.6, "Facebook", 2.0),
    ("STU010", "Smartphone", 7.8, "TikTok", 4.6),
    ("STU011", "Smartphone", 5.1, "WhatsApp", 2.2),
    ("STU012", "Laptop", 3.3, "YouTube", 1.3),
    ("STU013", "Smartphone", 6.0, "Instagram", 3.0),
    ("STU014", "Tablet", 3.1, "WhatsApp", 1.2),
    ("STU015", "Smartphone", 8.0, "TikTok", 5.1),
    ("STU016", "Laptop", 4.4, "YouTube", 2.1),
    ("STU017", "Smartphone", 5.6, "WhatsApp", 2.6),
    ("STU018", "Smartphone", 6.9, "Instagram", 3.7),
    ("STU019", "Laptop", 2.5, "Facebook", 0.9),
    ("STU020", "Smartphone", 7.3, "TikTok", 4.2),
    ("STU021", "Smartphone", 4.9, "YouTube", 2.3),
    ("STU022", "Tablet", 3.6, "WhatsApp", 1.4),
    ("STU023", "Laptop", 5.0, "Google Chrome", 2.5),
    ("STU024", "Smartphone", 6.1, "Instagram", 3.2),
    ("STU025", "Smartphone", 5.4, "WhatsApp", 2.4),
    ("STU026", "Laptop", 3.9, "YouTube", 1.7),
    ("STU027", "Smartphone", 7.6, "TikTok", 4.8),
    ("STU028", "Smartphone", 4.3, "Facebook", 1.9),
    ("STU029", "Tablet", 2.9, "WhatsApp", 0.8),
    ("STU030", "Smartphone", 6.5, "Instagram", 3.5),
    ("STU031", "Laptop", 4.7, "YouTube", 2.2),
    ("STU032", "Smartphone", 5.9, "WhatsApp", 2.7),
    ("STU033", "Smartphone", 7.0, "TikTok", 4.0),
    ("STU034", "Laptop", 3.5, "Facebook", 1.6),
    ("STU035", "Smartphone", 6.2, "Instagram", 3.3),
    ("STU036", "Smartphone", 5.0, "YouTube", 2.5),
    ("STU037", "Laptop", 4.2, "WhatsApp", 1.9),
    ("STU038", "Smartphone", 8.2, "TikTok", 5.8),
    ("STU039", "Smartphone", 4.8, "Google Chrome", 2.1),
    ("STU040", "Laptop", 5.5, "Instagram", 2.8),
]

PLATFORMS = ["Facebook", "Google Chrome", "Instagram", "TikTok", "WhatsApp", "YouTube"]
DEVICES = ["Laptop", "Smartphone", "Tablet"]


def write_sample_csv(path):
    """Write the same sample records to a CSV file that opens in Excel."""
    import csv

    with open(path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Student ID",
            "Device Type",
            "Daily Screen Time (hours)",
            "Most Used Platform",
            "Internet Usage (GB/day)",
        ])
        writer.writerows(STUDENT_RECORDS)


if __name__ == "__main__":
    from pathlib import Path

    output = Path(__file__).parent / "data" / "sample_student_usage.csv"
    output.parent.mkdir(parents=True, exist_ok=True)
    write_sample_csv(output)
    print(f"Created {len(STUDENT_RECORDS)} sample records at {output}")
