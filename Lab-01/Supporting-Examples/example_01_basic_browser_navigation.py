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

# Supporting Example 1 from Lab 01: Basic Browser Launch & Navigation

def main():
    driver = create_driver()
    try:
        driver.get("https://www.google.com")
        wait_for_page(driver)
        print("Title:", driver.title)

        driver.get("https://www.wikipedia.org")
        wait_for_page(driver)
        print("Title:", driver.title)

        driver.back()
        wait_for_page(driver)
        print("After Back:", driver.title)

        driver.forward()
        wait_for_page(driver)
        print("After Forward:", driver.title)

        driver.refresh()
        wait_for_page(driver)
        print("After Refresh:", driver.title)
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
