from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path
import time

driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(1)
    driver.find_element(By.ID, "submit").click()
    time.sleep(2)

    folder = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
    folder.mkdir(parents=True, exist_ok=True)
    driver.save_screenshot(str(folder / "task19_required_validation.png"))

    for field_id in ["firstName", "lastName", "userEmail"]:
        field = driver.find_element(By.ID, field_id)
        print(field_id, "border:", field.value_of_css_property("border-color"))

    print("Validation state recorded.")
    print("Check screenshot for visible form feedback.")
finally:
    driver.quit()
