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

# Lab 01 - Exercise 3: Three Website Navigation
# Open three websites, print each title and URL, go back twice, then forward once.

def main():
    driver = create_driver()
    websites = [
        "https://www.google.com",
        "https://www.wikipedia.org",
        "https://www.python.org",
    ]

    try:
        for number, url in enumerate(websites, start=1):
            driver.get(url)
            wait_for_page(driver)
            print(f"Website {number}")
            print("Title:", driver.title)
            print("URL:", driver.current_url)
            print("-" * 50)

        driver.back()
        wait_for_page(driver)
        print("After Back 1:", driver.title)

        driver.back()
        wait_for_page(driver)
        print("After Back 2:", driver.title)

        driver.forward()
        wait_for_page(driver)
        print("After Forward:", driver.title)
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
