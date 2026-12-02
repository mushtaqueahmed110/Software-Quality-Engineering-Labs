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

# Supporting Example 2 from Lab 01: Maximize Window & Read Page Info

def main():
    driver = create_driver()
    try:
        driver.get("https://www.python.org")
        wait_for_page(driver)
        print("Current URL:", driver.current_url)
        print("Page Title:", driver.title)
    finally:
        driver.quit()

if __name__ == "__main__":
    main()
