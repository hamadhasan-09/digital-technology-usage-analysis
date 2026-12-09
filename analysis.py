"""Basic Python calculations for the student usage dashboard."""


def summarize_students(students):
    """Calculate averages and category counts from student records."""
    total_records = len(students)

    if total_records == 0:
        return {
            "total_records": 0,
            "average_screen_time": 0,
            "average_internet_usage": 0,
            "platform_distribution": [],
            "device_distribution": [],
            "max_platform_count": 0,
            "max_device_count": 0,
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

        result = []
        for name, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
            result.append(
                {
                    "name": name,
                    "count": count,
                    "percentage": round(count * 100 / total_records, 1),
                }
            )

        return result

    platforms = make_distribution("platform")
    devices = make_distribution("device_type")

    return {
        "total_records": total_records,
        "average_screen_time": round(total_screen_time / total_records, 2),
        "average_internet_usage": round(total_internet_usage / total_records, 2),
        "platform_distribution": platforms,
        "device_distribution": devices,
        "max_platform_count": max(item["count"] for item in platforms),
        "max_device_count": max(item["count"] for item in devices),
    }
