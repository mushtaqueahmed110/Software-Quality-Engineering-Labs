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

# Lab 02 - Exercise 3: Count Links on Wikipedia

def main():
    driver = create_driver()
    try:
        driver.get("https://www.wikipedia.org")
        wait_for_page(driver)

        links = driver.find_elements(By.TAG_NAME, "a")
        print("Total links found on Wikipedia homepage:", len(links))
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
