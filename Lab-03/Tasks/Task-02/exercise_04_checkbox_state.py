from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)
wait = WebDriverWait(driver, 20)

try:
    driver.get("https://the-internet.herokuapp.com/checkboxes")

    checkboxes = wait.until(
        EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, "input[type='checkbox']")
        )
    )

    checkbox = checkboxes[0]
    initial = checkbox.is_selected()

    print("Student: Mushtaque Ahmed")
    print("Task: Checkbox State Verification")
    print("Initial checkbox state:", initial)

    checkbox.click()
    after_first = checkbox.is_selected()
    print("After first click:", after_first)

    checkbox.click()
    after_second = checkbox.is_selected()
    print("After second click:", after_second)

    print("Original state restored:", initial == after_second)

finally:
    driver.quit()
