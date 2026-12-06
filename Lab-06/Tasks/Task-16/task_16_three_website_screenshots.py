from selenium import webdriver
from pathlib import Path
from selenium.webdriver.support.ui import WebDriverWait

output = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
output.mkdir(parents=True, exist_ok=True)

websites = {
    "wikipedia": "https://www.wikipedia.org",
    "python": "https://www.python.org",
    "selenium": "https://www.selenium.dev"
}

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    for name, url in websites.items():
        driver.get(url)
        WebDriverWait(driver, 20).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )
        path = output / f"task16_{name}.png"
        driver.save_screenshot(str(path))
        print("Screenshot saved:", path)
finally:
    driver.quit()
