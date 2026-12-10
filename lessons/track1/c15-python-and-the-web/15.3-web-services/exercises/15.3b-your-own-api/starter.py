from flask import Flask, jsonify, redirect, render_template_string, request, url_for

# The tests do not start a real server: they call your routes directly, like visiting the pages.
# To see the site in a browser, run this on your own computer (pip install flask).
# Start from your 15.2b guestbook, then add an /api/names route that returns the names as JSON.
