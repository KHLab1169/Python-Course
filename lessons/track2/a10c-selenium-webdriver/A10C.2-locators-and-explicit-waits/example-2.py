# Uses guestbook.py and conftest.py from lesson A10C.1.
# A test that passes on a fast computer and fails now and then in CI: exercise A10C.2b fixes it.
# --- test_flaky.py ---
import time

from selenium.webdriver.common.by import By


def test_signing_shows_the_entry(driver, base_url):
    driver.implicitly_wait(3)
    driver.get(base_url + "/")
    driver.find_element(By.XPATH, "/html/body/form/label[1]/input").send_keys("Ada")
    driver.find_element(By.XPATH, "/html/body/form/label[2]/textarea").send_keys("Hi")
    driver.find_element(By.TAG_NAME, "button").click()
    time.sleep(1)
    assert driver.find_element(By.XPATH, "/html/body/ul/li[1]").text == "Ada: Hi"
