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

# Lab 02 - Exercise 5: Find Text Inputs with CSS Selector

def main():
    driver = create_driver()
    try:
        driver.get("https://www.w3schools.com/html/html_forms.asp")
        wait_for_page(driver)

        text_inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')
        print("Number of text input elements:", len(text_inputs))

        for index, element in enumerate(text_inputs, start=1):
            identifier = (
                element.get_attribute("id")
                or element.get_attribute("name")
                or element.get_attribute("placeholder")
                or "(no id, name, or placeholder)"
            )
            print(f"Input {index} identifier:", identifier)
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
