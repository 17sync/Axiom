"""Fault and reusable validation coverage."""

from unittest import TestCase

from utils.validation import clean_text, optional_datetime, positive_int, valid_email


class ValidationTests(TestCase):
    def test_email_and_text_validation(self):
        self.assertEqual(valid_email(" User@Example.edu "), "user@example.edu")
        with self.assertRaises(ValueError):
            valid_email("not-an-email")
        with self.assertRaises(ValueError):
            clean_text("   ")

    def test_bounded_integer_and_datetime_validation(self):
        self.assertEqual(positive_int("10"), 10)
        self.assertIsNone(optional_datetime(""))
        with self.assertRaises(ValueError):
            positive_int("0")
        with self.assertRaises(ValueError):
            optional_datetime("not-a-date")

