from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

def create_driver():
    # Selenium Manager handles the driver in a standard current Selenium setup.
    driver = webdriver.Chrome()
    driver.maximize_window()
    return driver

def wait_for_page(driver, timeout=15):
    WebDriverWait(driver, timeout).until(
        lambda browser: browser.execute_script("return document.readyState") == "complete"
    )

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Lab 02 - Exercise 4: Locate a Username Field
# The practice login page exposes the username input with id/name "username".
# CSS selector is used as the third distinct locator strategy.

def main():
    driver = create_driver()
    try:
        driver.get("https://practicetestautomation.com/practice-test-login/")
        wait = WebDriverWait(driver, 15)

        by_id = wait.until(EC.presence_of_element_located((By.ID, "username")))
        print("Username field found using ID:", by_id.get_attribute("id"))

        by_name = driver.find_element(By.NAME, "username")
        print("Username field found using NAME:", by_name.get_attribute("name"))

        by_css = driver.find_element(By.CSS_SELECTOR, "input#username")
        print("Username field found using CSS_SELECTOR:", by_css.get_attribute("type"))
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
