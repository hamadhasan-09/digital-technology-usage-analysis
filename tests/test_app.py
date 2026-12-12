import unittest

try:
    from app import app as flask_app
except ImportError:
    flask_app = None


@unittest.skipIf(flask_app is None, "Flask is not installed on this computer")
class DashboardTests(unittest.TestCase):
    def setUp(self):
        self.client = flask_app.test_client()

    def test_dashboard_renders_from_csv_without_javascript(self):
        response = self.client.get("/")
        page = response.get_data(as_text=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn("CSV demonstration data", page)
        self.assertIn("STU001", page)
        self.assertIn("STU040", page)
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


if __name__ == "__main__":
    unittest.main()
