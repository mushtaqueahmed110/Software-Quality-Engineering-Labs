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

# Lab 01 - Exercise 5: Refresh Verification
# Compare the page title before and after refreshing.

def main():
    driver = create_driver()
    try:
        driver.get("https://www.python.org")
        wait_for_page(driver)

        title_before_refresh = driver.title
        print("Title before refresh:", title_before_refresh)

        driver.refresh()
        wait_for_page(driver)

        title_after_refresh = driver.title
        print("Title after refresh:", title_after_refresh)

        if title_before_refresh == title_after_refresh:
            print("Result: The page title remained the same after refresh.")
        else:
            print("Result: The page title changed after refresh.")
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
