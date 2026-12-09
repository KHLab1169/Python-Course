from flask import Flask, redirect, render_template_string, request, url_for

# The tests do not start a real server: they call your routes directly, like visiting the pages.
# To see the site in a browser, run this on your own computer (pip install flask).
app = Flask(__name__)
names = []

# One page with a form (an input called name) that lists every name entered so far.
