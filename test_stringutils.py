import unittest

from stringutils import reverse_string, is_palindrome, count_vowels


class StringUtilsTest(unittest.TestCase):
    def test_reverse_string(self):
        self.assertEqual(reverse_string("hello"), "olleh")

    def test_is_palindrome(self):
        self.assertTrue(is_palindrome("racecar"))
        self.assertFalse(is_palindrome("hello"))


if __name__ == "__main__":
    unittest.main()
