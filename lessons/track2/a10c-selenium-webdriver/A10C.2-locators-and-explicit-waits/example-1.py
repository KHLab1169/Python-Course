# pip install selenium, then run: python waits.py
# --- waits.py ---
from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

PAGE = """data:text/html,<h1>Orders</h1><ul></ul>
<script>setTimeout(() => document.querySelector("ul").innerHTML = "<li>Tea x 2</li>", 500)</script>"""

options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
driver = webdriver.Chrome(options=options)
try:
    driver.get(PAGE)
    try:
        driver.find_element(By.CSS_SELECTOR, "li")
    except NoSuchElementException:
        print("straight away: no <li> yet")
    item = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "li")))
    print("after waiting:", item.text)

    heading = driver.find_element(By.TAG_NAME, "h1")
    driver.refresh()
    try:
        print(heading.text)
    except StaleElementReferenceException:
        print("after refresh: the old heading is stale")
    print("found again:", driver.find_element(By.TAG_NAME, "h1").text)
finally:
    driver.quit()
