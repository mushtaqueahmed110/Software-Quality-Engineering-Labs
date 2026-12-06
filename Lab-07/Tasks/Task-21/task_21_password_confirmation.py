from selenium import webdriver
from pathlib import Path

# DemoQA practice form does not provide a password confirmation field.
# This independent HTML test fixture demonstrates mismatch validation.

html = """
<html><body>
<h2>Registration Form</h2>
<input id="password" type="password" placeholder="Password">
<input id="confirm" type="password" placeholder="Confirm Password">
<button id="register" onclick="
document.getElementById('message').textContent =
document.getElementById('password').value ===
document.getElementById('confirm').value
? 'Passwords match' : 'Passwords do not match';
">Register</button>
<p id="message"></p>
</body></html>
"""

driver = webdriver.Chrome()
try:
    driver.get("data:text/html;charset=utf-8," + html)
    driver.find_element("id", "password").send_keys("Password123")
    driver.find_element("id", "confirm").send_keys("Different123")
    driver.find_element("id", "register").click()

    message = driver.find_element("id", "message").text
    print("Password confirmation result:", message)
    assert message == "Passwords do not match"
    print("TEST PASSED: Mismatched passwords detected.")

    folder = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
    folder.mkdir(parents=True, exist_ok=True)
    driver.save_screenshot(str(folder / "task21_password_mismatch.png"))
finally:
    driver.quit()
