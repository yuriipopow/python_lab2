import unittest
from src.main import rabin_karp

class TestRabinKarp(unittest.TestCase):
    def test_found_once(self):
        self.assertEqual(rabin_karp("hello world", "world"), [6])

    def test_found_multiple(self):
        self.assertEqual(rabin_karp("abcabcabc", "abc"), [0, 3, 6])

    def test_not_found(self):
        self.assertEqual(rabin_karp("abcdefg", "xyz"), [])

    def test_empty_needle(self):
        self.assertEqual(rabin_karp("abcdef", ""), [])

    def test_empty_haystack(self):
        self.assertEqual(rabin_karp("", "abc"), [])

    def test_needle_longer_than_haystack(self):
        self.assertEqual(rabin_karp("abc", "abcdef"), [])

    def test_full_match(self):
        self.assertEqual(rabin_karp("abc", "abc"), [0])

if __name__ == "__main__":
    unittest.main()