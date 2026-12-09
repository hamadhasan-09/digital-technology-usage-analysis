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


if __name__ == "__main__":
    unittest.main()
