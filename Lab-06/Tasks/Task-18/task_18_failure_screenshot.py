import unittest
from selenium import webdriver
from pathlib import Path
from datetime import datetime

class ScreenshotTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("https://www.google.com")

    def tearDown(self):
        result = getattr(self, "_outcome", None)
        test_result = getattr(result, "result", None)
        failed = bool(test_result and (
            test_result.failures or test_result.errors
        ))
        if failed:
            folder = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
            folder.mkdir(parents=True, exist_ok=True)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = folder / f"failure_{timestamp}.png"
            self.driver.save_screenshot(str(path))
            print("Failure screenshot saved:", path)
        self.driver.quit()

    def test_google_title(self):
        self.assertIn("Google", self.driver.title)

if __name__ == "__main__":
    unittest.main(verbosity=2)
