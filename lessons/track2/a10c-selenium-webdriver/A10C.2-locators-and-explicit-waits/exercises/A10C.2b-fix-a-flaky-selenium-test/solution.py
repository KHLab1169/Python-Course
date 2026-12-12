# Uses guestbook.py and conftest.py from lesson A10C.1.
# Problems in the original:
# 1. implicitly_wait(3): every find retries, and an absence check would always take 3 s.
# 2. Absolute XPaths (/html/body/form/label[1]/input): break with any layout change.
# 3. By.TAG_NAME "button": the first button on the page, whichever it is.
# 4. time.sleep(1) then one read: too short on a slow machine, so it reads the old page.
# --- test_fixed.py ---
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

COUNT = (By.CSS_SELECTOR, "[data-testid=count]")
ENTRIES = (By.CSS_SELECTOR, "ul[aria-label=Entries] li")


def sign(driver, name, message):
    driver.find_element(By.NAME, "name").send_keys(name)
    driver.find_element(By.NAME, "message").send_keys(message)
    driver.find_element(By.XPATH, "//button[normalize-space()='Sign']").click()


def test_signing_shows_the_entry(driver, base_url):
    driver.get(base_url + "/")
    sign(driver, "Ada", "Hi")
    WebDriverWait(driver, 5).until(EC.text_to_be_present_in_element(COUNT, "1 entries"))
    assert driver.find_element(*ENTRIES).text == "Ada: Hi"


def test_refused_entry_is_not_listed(driver, base_url):
    driver.get(base_url + "/")
    sign(driver, "Ada", "")
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[role=alert]")))
    assert driver.find_elements(*ENTRIES) == []
