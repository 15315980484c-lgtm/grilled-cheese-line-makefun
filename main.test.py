import unittest

from main import ENTRY


class TestEntry(unittest.TestCase):
    def test_length_within_limit(self):
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 200)

    def test_target_length(self):
        self.assertGreaterEqual(len(ENTRY), 150)
        self.assertLessEqual(len(ENTRY), 195)

    def test_single_sentence(self):
        self.assertTrue(ENTRY.endswith("."))
        self.assertEqual(ENTRY.count("."), 1)
        self.assertNotIn("\n", ENTRY)

    def test_covers_recipe_elements(self):
        lowered = ENTRY.lower()
        for term in ("sourdough", "cheddar", "butter", "low", "150c", "3 min"):
            self.assertIn(term, lowered)

    def test_trick_last(self):
        self.assertIn("Parmesan", ENTRY)
        self.assertTrue(ENTRY.endswith("lacy cheese shell."))


if __name__ == "__main__":
    unittest.main()
