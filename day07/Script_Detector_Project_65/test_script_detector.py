import unittest
from main import detect_script


class TestScriptDetector(unittest.TestCase):

    def test_devanagari(self):
        self.assertEqual(
            detect_script("नमस्कार"),
            {"script": "devanagari", "devanagari_percent": 100}
        )

    def test_english(self):
        self.assertEqual(
            detect_script("Hello"),
            {"script": "english", "devanagari_percent": 0}
        )

    def test_mixed(self):
        self.assertEqual(
            detect_script("मला blue shirt हवा"),
            {"script": "mixed", "devanagari_percent": 40}
        )

    def test_numbers(self):
        self.assertEqual(
            detect_script("12345"),
            {"script": "none", "devanagari_percent": 0}
        )

    def test_empty(self):
        self.assertEqual(
            detect_script(""),
            {"script": "none", "devanagari_percent": 0}
        )


if __name__ == "__main__":
    unittest.main()
