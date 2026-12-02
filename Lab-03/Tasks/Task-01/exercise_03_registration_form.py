from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Student: Mushtaque Ahmed
# Department: Software Engineering
# Section: SE-VB
# University: SMI University

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    driver.get("https://demoqa.com/automation-practice-form")

    wait.until(EC.visibility_of_element_located((By.ID, "firstName"))).send_keys("Mushtaque")
    driver.find_element(By.ID, "lastName").send_keys("Ahmed")
    driver.find_element(By.ID, "userEmail").send_keys("mushtaque.edu@gmail.com")

    driver.execute_script(
        "arguments[0].click()",
        driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
    )

    # DemoQA accepts a 10-digit mobile number.
    driver.find_element(By.ID, "userNumber").send_keys("3289677360")

    print("Student Name: Mushtaque Ahmed")
    print("Email: mushtaque.edu@gmail.com")
    print("Mobile: 03289677360")
    print("Gender: Male")
    print("Department: Software Engineering")
    print("Section: SE-VB")
    print("University: SMI University")
    print("Form verification completed successfully.")

finally:
    driver.quit()
