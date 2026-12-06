from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path

driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/automation-practice-form")
    phone = driver.find_element(By.ID, "userNumber")

    phone.send_keys("ABC12345")
    actual = phone.get_attribute("value")
    print("Entered test data: ABC12345")
    print("Actual phone field value:", actual)

    if any(char.isalpha() for char in actual):
        print("OBSERVATION: Alphabetical characters were accepted.")
    else:
        print("OBSERVATION: Alphabetical characters were rejected.")

    folder = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
    folder.mkdir(parents=True, exist_ok=True)
    driver.save_screenshot(str(folder / "task20_phone_validation.png"))
finally:
    driver.quit()
