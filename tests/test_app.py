import unittest

try:
    from app import app as flask_app
except ImportError:
    flask_app = None


@unittest.skipIf(flask_app is None, "Flask is not installed on this computer")
class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.client = flask_app.test_client()

    def test_summary_api_returns_json_metrics(self):
        response = self.client.get("/api/summary")
        data = response.get_json()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(data["total_records"], 20)
        self.assertIn("average_screen_time", data)
        self.assertEqual(sum(item["count"] for item in data["platform_distribution"]), 20)

    def test_dashboard_renders_from_csv_without_javascript(self):
        response = self.client.get("/")
        page = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn("Sample dataset", page)
        self.assertIn("STU001", page)
        self.assertIn("STU020", page)
        self.assertNotIn("STU040", page)
        self.assertIn("<table>", page)
        self.assertNotIn("<script", page.lower())

    def test_dashboard_shows_updated_sections_and_live_findings(self):
        response = self.client.get("/")
        page = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn("Most-used platform", page)
        self.assertIn("Key findings", page)
        self.assertIn("WhatsApp", page)
        self.assertIn("Smartphone", page)
        self.assertIn("Student usage records", page)
        self.assertIn("Daily screen-time ranges", page)
        self.assertIn("Daily internet usage ranges", page)


if __name__ == "__main__":
    unittest.main()
