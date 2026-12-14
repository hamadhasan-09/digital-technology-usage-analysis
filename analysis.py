"""Basic Python calculations for the student usage dashboard."""


def summarize_students(students):
    """Calculate averages and usage distributions from student records."""
    total_records = len(students)

    if total_records == 0:
        return {
            "total_records": 0,
            "average_screen_time": 0,
            "average_internet_usage": 0,
            "platform_distribution": [],
            "device_distribution": [],
            "screen_time_distribution": [],
            "internet_usage_distribution": [],
        }

    total_screen_time = sum(float(student.get("screen_time") or 0) for student in students)
    total_internet_usage = sum(
        float(student.get("internet_usage") or 0) for student in students
    )

    def make_distribution(field_name):
        counts = {}
        for student in students:
            name = str(student.get(field_name) or "Unknown")
            counts[name] = counts.get(name, 0) + 1

        return [
            {
                "name": name,
                "count": count,
                "percentage": round(count * 100 / total_records, 1),
            }
            for name, count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))
        ]

    def make_range_distribution(field_name, ranges):
        values = [float(student.get(field_name) or 0) for student in students]
        result = []
        for label, lower, upper in ranges:
            count = sum(
                1 for value in values
                if value >= lower and (upper is None or value < upper)
            )
            result.append({
                "name": label,
                "count": count,
                "percentage": round(count * 100 / total_records, 1),
            })
        return result

    return {
        "total_records": total_records,
        "average_screen_time": round(total_screen_time / total_records, 2),
        "average_internet_usage": round(total_internet_usage / total_records, 2),
        "platform_distribution": make_distribution("platform"),
        "device_distribution": make_distribution("device_type"),
        "screen_time_distribution": make_range_distribution(
            "screen_time",
            [("Under 4 hours", 0, 4), ("4–6 hours", 4, 6),
             ("6–8 hours", 6, 8), ("8 hours or more", 8, None)],
        ),
        "internet_usage_distribution": make_range_distribution(
            "internet_usage",
            [("Under 2 GB", 0, 2), ("2–4 GB", 2, 4), ("4 GB or more", 4, None)],
        ),
    }
