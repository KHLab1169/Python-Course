# --- test_board.py ---
# Put this next to board.py from P7.2b and run: python -m unittest test_board.py
import os
import tempfile
import unittest

from board import app


class EscapingTest(unittest.TestCase):
    def setUp(self):
        # Each test gets its own empty database file.
        handle, self.db_path = tempfile.mkstemp(suffix=".db")
        os.close(handle)
        app.config["DATABASE"] = self.db_path
        self.client = app.test_client()

    def tearDown(self):
        os.remove(self.db_path)

    def post(self, subject, text):
        return self.client.post("/post", data={
            "subject": subject, "sender": "Mallory", "text": text, "reply_to": ""})

    def test_script_in_text_is_shown_not_run(self):
        self.post("Hello", "<script>alert('gotcha')</script>")
        page = self.client.get("/message/1").text
        self.assertIn("&lt;script&gt;", page)
        self.assertNotIn("<script>", page)

    def test_html_in_subject_is_escaped_on_the_list(self):
        self.post("<b>Bold</b> & loud", "text")
        page = self.client.get("/").text
        self.assertIn("&lt;b&gt;Bold&lt;/b&gt; &amp; loud", page)
        self.assertNotIn("<b>Bold</b>", page)


if __name__ == "__main__":
    unittest.main()
