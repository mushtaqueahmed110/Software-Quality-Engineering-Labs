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

# Lab 01 - Exercise 6: Complete Navigation Test
# Maximize Chrome, open two sites, use Back, Forward and Refresh.

def main():
    driver = create_driver()
    try:
        driver.get("https://www.google.com")
        wait_for_page(driver)
        print("First website title:", driver.title)
        print("First website URL:", driver.current_url)

        driver.get("https://www.wikipedia.org")
        wait_for_page(driver)
        print("Second website title:", driver.title)
        print("Second website URL:", driver.current_url)

        driver.back()
        wait_for_page(driver)
        print("Title after Back:", driver.title)

        driver.forward()
        wait_for_page(driver)
        print("Title after Forward:", driver.title)

        driver.refresh()
        wait_for_page(driver)
        print("Title after Refresh:", driver.title)
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
