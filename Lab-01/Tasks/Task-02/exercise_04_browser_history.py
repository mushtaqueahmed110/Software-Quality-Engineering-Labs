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

# Lab 01 - Exercise 4: Browser History
# Open three pages, go back twice, print the title, then go forward once.

def main():
    driver = create_driver()
    pages = [
        "https://www.google.com",
        "https://www.wikipedia.org",
        "https://www.python.org",
    ]

    try:
        for url in pages:
            driver.get(url)
            wait_for_page(driver)
            print("Opened:", driver.title)

        driver.back()
        wait_for_page(driver)
        driver.back()
        wait_for_page(driver)
        print("Title after two Back operations:", driver.title)

        driver.forward()
        wait_for_page(driver)
        print("Title after one Forward operation:", driver.title)
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
