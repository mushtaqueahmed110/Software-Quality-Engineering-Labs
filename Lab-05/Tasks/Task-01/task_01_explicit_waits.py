from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 20)

    buttons = [
        ("enableAfter", "Delayed enable button"),
        ("colorChange", "Color change button"),
        ("visibleAfter", "Delayed visibility button")
    ]

    for element_id, description in buttons:
        button = wait.until(
            EC.element_to_be_clickable((By.ID, element_id))
        )
        print(description, "is ready:", button.text)
        button.click()
        print(description, "clicked successfully")

    print("ALL EXPLICIT WAIT TESTS COMPLETED")
finally:
    driver.quit()
