
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")
    wait = WebDriverWait(driver, 15)

    # Remove obstructive advertisements
    driver.execute_script("""
        document.querySelectorAll(
            'iframe, .ad, #adplus-anchor'
        ).forEach(el => el.remove());
    """)

    # Simple Alert
    driver.find_element(By.ID, "alertButton").click()
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Simple alert:", alert.text)
    alert.accept()

    # Confirmation Dialog
    confirm_button = driver.find_element(By.ID, "confirmButton")
    driver.execute_script("arguments[0].click();", confirm_button)
    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("Confirm alert:", confirm.text)
    confirm.dismiss()
    print("Confirm result:",
          driver.find_element(By.ID, "confirmResult").text)

    # Prompt Dialog
    prompt_button = driver.find_element(By.ID, "promtButton")
    driver.execute_script(
        "arguments[0].scrollIntoView({block:'center'});",
        prompt_button
    )
    driver.execute_script(
        "arguments[0].click();", prompt_button
    )

    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)
    prompt.send_keys("Mushtaque Ahmed")
    prompt.accept()

    print("Prompt response:",
          driver.find_element(By.ID, "promptResult").text)

    print("ALL THREE ALERT TESTS COMPLETED SUCCESSFULLY")

finally:
    driver.quit()

