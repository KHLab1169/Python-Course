from flask import Flask

# The tests do not start a real server: they call your routes directly, like visiting the pages.
# To see the site in a browser, run this on your own computer (pip install flask).
app = Flask(__name__)

# A home page at / and a greeting page at /hello/<name>
