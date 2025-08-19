import unittest
import datetime
from anonymizer.anonymizer import (
    anonymize_name,
    anonymize_date_of_birth,
    anonymize_age,
    anonymize_email,
    anonymize_data,
)

class TestAnonymizer(unittest.TestCase):

    def test_anonymize_name(self):
        original_name = "John Doe"
        anonymized_name = anonymize_name(original_name)
        self.assertIsInstance(anonymized_name, str)
        self.assertNotEqual(original_name, anonymized_name)

    def test_anonymize_date_of_birth(self):
        original_dob = datetime.date(1990, 1, 1)
        anonymized_dob = anonymize_date_of_birth(original_dob)
        self.assertIsInstance(anonymized_dob, datetime.date)
        # It's possible to get the same date, but highly unlikely
        self.assertNotEqual(original_dob, anonymized_dob)

    def test_anonymize_age(self):
        original_age = 30
        anonymized_age = anonymize_age(original_age)
        self.assertIsInstance(anonymized_age, int)
        self.assertTrue(18 <= anonymized_age <= 90)

    def test_anonymize_email(self):
        original_email = "john.doe@example.com"
        anonymized_email = anonymize_email(original_email)
        self.assertIsInstance(anonymized_email, str)
        self.assertNotEqual(original_email, anonymized_email)
        self.assertIn("@", anonymized_email)

    def test_anonymize_data(self):
        original_data = {
            "name": "Jane Doe",
            "email": "jane.doe@example.com",
            "age": 45,
            "city": "New York",
        }
        fields_to_anonymize = ["name", "email"]
        anonymized_data = anonymize_data(original_data, fields_to_anonymize)

        self.assertNotEqual(original_data["name"], anonymized_data["name"])
        self.assertNotEqual(original_data["email"], anonymized_data["email"])
        self.assertEqual(original_data["age"], anonymized_data["age"])
        self.assertEqual(original_data["city"], anonymized_data["city"])

if __name__ == '__main__':
    unittest.main()
