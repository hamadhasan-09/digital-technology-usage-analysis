import unittest

from sample_data import STUDENT_RECORDS


class SampleDataTests(unittest.TestCase):
    def test_sample_size_is_between_30_and_50(self):
        self.assertGreaterEqual(len(STUDENT_RECORDS), 30)
        self.assertLessEqual(len(STUDENT_RECORDS), 50)

    def test_student_ids_are_unique(self):
        student_ids = [record[0] for record in STUDENT_RECORDS]
        self.assertEqual(len(student_ids), len(set(student_ids)))

    def test_each_record_has_five_fields(self):
        for record in STUDENT_RECORDS:
            self.assertEqual(len(record), 5)

    def test_numeric_usage_values_are_positive(self):
        for record in STUDENT_RECORDS:
            self.assertGreater(record[2], 0)
            self.assertGreater(record[4], 0)


if __name__ == "__main__":
    unittest.main()
