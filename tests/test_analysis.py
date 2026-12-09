import unittest

from analysis import summarize_students
from sample_data import STUDENT_RECORDS


class AnalysisTests(unittest.TestCase):
    def setUp(self):
        self.students = [
            {
                "student_id": record[0],
                "device_type": record[1],
                "screen_time": record[2],
                "platform": record[3],
                "internet_usage": record[4],
            }
            for record in STUDENT_RECORDS
        ]

    def test_total_record_count(self):
        result = summarize_students(self.students)
        self.assertEqual(result["total_records"], 40)

    def test_average_screen_time(self):
        result = summarize_students(self.students)
        expected = sum(record[2] for record in STUDENT_RECORDS) / 40
        self.assertEqual(result["average_screen_time"], round(expected, 2))

    def test_average_internet_usage(self):
        result = summarize_students(self.students)
        expected = sum(record[4] for record in STUDENT_RECORDS) / 40
        self.assertEqual(result["average_internet_usage"], round(expected, 2))

    def test_platform_counts_add_up_to_total(self):
        result = summarize_students(self.students)
        total = sum(item["count"] for item in result["platform_distribution"])
        self.assertEqual(total, 40)

    def test_device_counts_add_up_to_total(self):
        result = summarize_students(self.students)
        total = sum(item["count"] for item in result["device_distribution"])
        self.assertEqual(total, 40)

    def test_empty_data_returns_zero_summary(self):
        result = summarize_students([])
        self.assertEqual(result["total_records"], 0)
        self.assertEqual(result["average_screen_time"], 0)
        self.assertEqual(result["average_internet_usage"], 0)
        self.assertEqual(result["platform_distribution"], [])
        self.assertEqual(result["device_distribution"], [])


if __name__ == "__main__":
    unittest.main()
