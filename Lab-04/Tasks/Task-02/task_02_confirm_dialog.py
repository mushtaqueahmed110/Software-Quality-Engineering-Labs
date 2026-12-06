from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/alerts")
    driver.find_element(By.ID, "confirmButton").click()
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Dialog message:", alert.text)
    alert.dismiss()
    result = driver.find_element(By.ID, "confirmResult").text
    print("Result after dismissing:", result)
    assert "Cancel" in result
    print("TEST PASSED")
finally:
    driver.quit()
