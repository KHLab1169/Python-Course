# pip install selenium flask, then run: python helpers.py
# --- helpers.py ---
import logging
import threading

from flask import Flask, request
from markupsafe import escape
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from werkzeug.serving import make_server

logging.getLogger("werkzeug").setLevel(logging.WARNING)   # no request log in the output
app = Flask(__name__)
FORM = """<!doctype html><title>Shifts</title>
<style>.tip { visibility: hidden } .help:hover .tip { visibility: visible }</style>
<form method="post">
  <select name="day"><option>Mon</option><option>Tue</option><option>Wed</option></select>
  <input name="start" type="time"> <input name="end" type="time">
  <button>Add shift</button>
</form>
<p class="help">Hours? <span class="tip">Shifts end before midnight.</span></p>
<table>{rows}</table>"""


@app.route("/", methods=["GET", "POST"])
def home():
    rows = ""
    if request.method == "POST":
        f = request.form
        rows = f"<tr><td>{escape(f['day'])}</td><td>{escape(f['start'])}</td><td>{escape(f['end'])}</td></tr>"  # escape what the form sent
    return FORM.replace("{rows}", rows)


server = make_server("127.0.0.1", 0, app)
threading.Thread(target=server.serve_forever, daemon=True).start()
options = webdriver.ChromeOptions()
options.add_argument("--headless=new")
driver = webdriver.Chrome(options=options)
try:
    driver.get(f"http://127.0.0.1:{server.server_port}/")
    Select(driver.find_element(By.NAME, "day")).select_by_visible_text("Tue")
    for name, value in [("start", "09:00"), ("end", "17:30")]:
        field = driver.find_element(By.NAME, name)
        driver.execute_script("arguments[0].value = arguments[1]", field, value)
    tip = driver.find_element(By.CLASS_NAME, "tip")
    print("tip visible before hover:", tip.is_displayed())
    ActionChains(driver).move_to_element(driver.find_element(By.CLASS_NAME, "help")).perform()
    print("tip visible after hover:", tip.is_displayed())
    driver.find_element(By.TAG_NAME, "button").click()
    row = WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.CSS_SELECTOR, "tr")))
    print("saved row:", row.text)
finally:
    driver.quit()
    server.shutdown()
