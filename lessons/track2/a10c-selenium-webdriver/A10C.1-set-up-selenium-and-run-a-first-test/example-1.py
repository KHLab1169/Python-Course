# pip install selenium, then run: python explore.py
# --- explore.py ---
from selenium import webdriver
from selenium.webdriver.common.by import By

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
driver = webdriver.Chrome(options=options)
try:
    driver.get("data:text/html,<title>Menu</title><h1>Today</h1><ul><li>Soup</li><li>Pie</li></ul>")
    print("title:", driver.title)
    print("heading:", driver.find_element(By.TAG_NAME, "h1").text)
    print("items:", [li.text for li in driver.find_elements(By.CSS_SELECTOR, "li")])
finally:
    driver.quit()
