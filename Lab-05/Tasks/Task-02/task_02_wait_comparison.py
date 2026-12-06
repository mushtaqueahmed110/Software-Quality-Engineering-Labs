from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from time import perf_counter

url = "https://demoqa.com/dynamic-properties"

# Implicit wait test
driver = webdriver.Chrome()
try:
    driver.implicitly_wait(10)
    driver.get(url)
    start = perf_counter()
    button = driver.find_element(By.ID, "enableAfter")
    implicit_time = perf_counter() - start
    print("Implicit wait located:", button.text)
    print(f"Implicit wait time: {implicit_time:.2f} seconds")
finally:
    driver.quit()

# Explicit wait test
driver = webdriver.Chrome()
try:
    driver.get(url)
    start = perf_counter()
    button = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.ID, "enableAfter"))
    )
    explicit_time = perf_counter() - start
    print("Explicit wait located:", button.text)
    print(f"Explicit wait time: {explicit_time:.2f} seconds")
finally:
    driver.quit()

print("Comparison completed. Times depend on page loading and network.")
