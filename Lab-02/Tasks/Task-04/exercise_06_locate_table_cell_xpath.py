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

# Lab 02 - Exercise 6: Locate the 2nd <td> in the 3rd <tr> using XPath.
# The W3Schools customers table is used as the example HTML table.

def main():
    driver = create_driver()
    try:
        driver.get("https://www.w3schools.com/html/html_tables.asp")
        wait = WebDriverWait(driver, 15)

        xpath = '(//table[@id="customers"]//tr)[3]/td[2]'
        cell = wait.until(EC.presence_of_element_located((By.XPATH, xpath)))

        print("XPath:", xpath)
        print("Located table cell text:", cell.text)
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
