from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    driver.get("https://demoqa.com/alerts")

    driver.execute_script("""
        document.querySelectorAll(
            'iframe, .ad, #adplus-anchor, [id^="google_ads"]'
        ).forEach(el => el.remove());
    """)

    prompt_button = wait.until(
        EC.presence_of_element_located((By.ID, "promtButton"))
    )

    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        prompt_button
    )

    driver.execute_script("arguments[0].click();", prompt_button)

    alert = wait.until(EC.alert_is_present())
    print("Prompt message:", alert.text)

    alert.send_keys("Mushtaque Ahmed")
    alert.accept()

    result = wait.until(
        EC.visibility_of_element_located((By.ID, "promptResult"))
    )

    print("Prompt response:", result.text)

    assert "Mushtaque Ahmed" in result.text
    print("TEST PASSED: Prompt input and response verified.")

except Exception as error:
    print("TEST FAILED:", repr(error))
    raise

finally:
    driver.quit()
