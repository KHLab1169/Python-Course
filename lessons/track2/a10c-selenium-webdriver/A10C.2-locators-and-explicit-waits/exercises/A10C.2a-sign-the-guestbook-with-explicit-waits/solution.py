# Uses guestbook.py and conftest.py from lesson A10C.1.
# --- test_guestbook.py ---
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

COUNT = (By.CSS_SELECTOR, "[data-testid=count]")
ALERT = (By.CSS_SELECTOR, "[role=alert]")
ENTRIES = (By.CSS_SELECTOR, "ul[aria-label=Entries] li")


def sign(driver, name, message):
    driver.find_element(By.NAME, "name").send_keys(name)
    driver.find_element(By.NAME, "message").send_keys(message)
    driver.find_element(By.XPATH, "//button[normalize-space()='Sign']").click()


def wait_for_count(driver, n):
    WebDriverWait(driver, 5).until(EC.text_to_be_present_in_element(COUNT, f"{n} entries"))


def test_two_entries_in_order(driver, base_url):
    driver.get(base_url + "/")
    sign(driver, "Ada", "First")
    wait_for_count(driver, 1)
    sign(driver, "Bo", "Second")
    wait_for_count(driver, 2)
    assert [e.text for e in driver.find_elements(*ENTRIES)] == ["Ada: First", "Bo: Second"]


def test_empty_name_is_refused(driver, base_url):
    driver.get(base_url + "/")
    sign(driver, "", "Hello")
    alert = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(ALERT))
    assert alert.text == "Name and message are both required."


def test_message_of_200_characters_is_accepted(driver, base_url):
    driver.get(base_url + "/")
    sign(driver, "Ada", "x" * 200)
    wait_for_count(driver, 1)


def test_message_of_201_characters_is_refused(driver, base_url):
    driver.get(base_url + "/")
    sign(driver, "Ada", "x" * 201)
    alert = WebDriverWait(driver, 5).until(EC.visibility_of_element_located(ALERT))
    assert alert.text == "Messages are limited to 200 characters."


def test_html_is_shown_as_text(driver, base_url):
    driver.get(base_url + "/")
    sign(driver, "Ada", "<b>bold</b>")
    wait_for_count(driver, 1)
    entry = driver.find_element(*ENTRIES)
    assert entry.text == "Ada: <b>bold</b>"
    assert entry.find_elements(By.XPATH, ".//b[text()='bold']") == []
