from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/select-menu")
    driver.maximize_window()

    element = WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.ID, "oldSelectMenu"))
    )
    dropdown = Select(element)

    print("Student: Mushtaque Ahmed")
    print("Task: Dropdown Selection")

    dropdown.select_by_visible_text("Blue")
    print("Selected by visible text:", dropdown.first_selected_option.text)

    dropdown.select_by_index(2)
    print("Selected by index:", dropdown.first_selected_option.text)

    dropdown.select_by_value("2")
    print("Selected by value:", dropdown.first_selected_option.text)
finally:
    driver.quit()
