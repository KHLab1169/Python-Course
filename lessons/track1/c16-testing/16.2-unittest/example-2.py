import unittest

def word_count(text):
    return len(text.split(" "))          # bug: double spaces count as extra words

class WordCountTest(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(word_count("tea for two"), 3)

    def test_extra_spaces(self):
        self.assertEqual(word_count("tea  for   two"), 3)

import io, re
stream = io.StringIO()
unittest.main(argv=["tests"], exit=False, testRunner=unittest.TextTestRunner(stream=stream))
print(re.sub(r" in [\d.]+s", "", stream.getvalue()).strip())

# The same tests in pytest style (saved in test_words.py, run with: pytest)
def test_simple():
    assert word_count("tea for two") == 3