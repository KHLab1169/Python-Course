# Uses guestbook.py and conftest.py from lesson A10C.1.
# --- test_signing.py ---
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

COUNT = (By.CSS_SELECTOR, "[data-testid=count]")


def sign(driver, name, message):
    driver.find_element(By.NAME, "name").send_keys(name)
    driver.find_element(By.NAME, "message").send_keys(message)
    driver.find_element(By.XPATH, "//button[normalize-space()='Sign']").click()


def test_signing_adds_an_entry(driver, base_url):
    driver.get(base_url + "/")
    sign(driver, "Ada", "Lovely tea")
    WebDriverWait(driver, 5).until(EC.text_to_be_present_in_element(COUNT, "1 entries"))
    entries = driver.find_elements(By.CSS_SELECTOR, "ul[aria-label=Entries] li")
    assert [e.text for e in entries] == ["Ada: Lovely tea"]


def test_empty_message_is_refused(driver, base_url):
    driver.get(base_url + "/")
    sign(driver, "Ada", "   ")
    alert = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[role=alert]")))
    assert alert.text == "Name and message are both required."
    assert driver.find_element(*COUNT).text == "0 entries"
