"""Twenty fictional student records for project demonstration."""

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
]


def write_sample_csv(path):
    """Write the sample records to a CSV file that opens in Excel."""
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
