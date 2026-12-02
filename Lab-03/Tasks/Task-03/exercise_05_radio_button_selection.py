from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    male = driver.find_element(By.ID, "gender-radio-1")
    female = driver.find_element(By.ID, "gender-radio-2")

    driver.execute_script("arguments[0].click()", driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']"))
    print("Student: Mushtaque Ahmed")
    print("Task: Gender Radio Button Selection")
    print("Male selected:", male.is_selected())

    driver.execute_script("arguments[0].click()", driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']"))
    print("Female selected:", female.is_selected())
    print("Male after changing selection:", male.is_selected())
finally:
    driver.quit()
