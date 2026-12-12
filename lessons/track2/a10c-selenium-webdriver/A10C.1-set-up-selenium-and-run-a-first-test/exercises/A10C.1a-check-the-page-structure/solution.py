# Uses guestbook.py and conftest.py from lesson A10C.1.
# --- test_structure.py ---
from selenium.webdriver.common.by import By


def test_one_main_heading(driver, base_url):
    driver.get(base_url + "/")
    headings = driver.find_elements(By.TAG_NAME, "h1")
    assert [h.text for h in headings] == ["Guestbook"]


def test_form_has_fields_and_button(driver, base_url):
    driver.get(base_url + "/")
    assert driver.find_element(By.NAME, "name").tag_name == "input"
    assert driver.find_element(By.NAME, "message").tag_name == "textarea"
    assert driver.find_element(By.XPATH, "//button[normalize-space()='Sign']").is_displayed()


def test_second_heading(driver, base_url):
    driver.get(base_url + "/")
    assert driver.find_element(By.TAG_NAME, "h2").text == "Signed so far"
