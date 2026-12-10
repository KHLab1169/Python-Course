import unittest

def word_count(text):
    return len(text.split())

class WordCountTest(unittest.TestCase):
    def test_simple_sentence(self):
        self.assertEqual(word_count("tea for two"), 3)

    def test_extra_spaces(self):
        self.assertEqual(word_count("  lots   of   space  "), 3)

    def test_empty_text(self):
        self.assertEqual(word_count(""), 0)

if __name__ == "__main__":
    unittest.main(verbosity=2)   # find every method starting with test_ and run it
