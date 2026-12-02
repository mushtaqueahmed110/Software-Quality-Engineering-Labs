# Lab 02 — XPath Reference

Examples from the lab handout:

```python
# Relative XPath using an attribute
elem = driver.find_element(By.XPATH, '//input[@name="username"]')

# XPath using exact visible text
link = driver.find_element(By.XPATH, '//a[text()="Sign In"]')

# XPath using partial visible text
link2 = driver.find_element(By.XPATH, '//a[contains(text(),"Sign")]')

# XPath using a parent-child relationship
child = driver.find_element(By.XPATH, '//div[@class="header"]/span')
```

Relative XPath is generally preferred over absolute XPath because absolute paths are fragile when page structure changes.
