from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pathlib import Path

output = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
output.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.get("https://www.python.org")
    header = WebDriverWait(driver, 20).until(
        lambda d: d.find_element(By.TAG_NAME, "header")
    )
    path = output / "task17_header.png"
    header.screenshot(str(path))
    print("Header screenshot saved:", path)
finally:
    driver.quit()
