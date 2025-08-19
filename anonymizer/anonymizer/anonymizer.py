import datetime
import random
from faker import Faker

fake = Faker()

def anonymize_name(name: str) -> str:
    """
    Replaces a full name with a fake name.
    """
    return fake.name()

def anonymize_date_of_birth(dob: datetime.date) -> datetime.date:
    """
    Replaces a date of birth with a random date.
    """
    return fake.date_of_birth(minimum_age=18, maximum_age=90)

def anonymize_age(age: int) -> int:
    """
    Replaces an age with a random age.
    """
    return random.randint(18, 90)

def anonymize_email(email: str) -> str:
    """
    Replaces an email with a fake email.
    """
    return fake.email()

def anonymize_data(data: dict, fields_to_anonymize: list) -> dict:
    """
    Anonymizes specified fields in a dictionary.
    """
    anonymized_data = data.copy()
    for field in fields_to_anonymize:
        if field in anonymized_data:
            if field == 'name':
                anonymized_data[field] = anonymize_name(anonymized_data[field])
            elif field == 'date_of_birth':
                anonymized_data[field] = anonymize_date_of_birth(anonymized_data[field])
            elif field == 'age':
                anonymized_data[field] = anonymize_age(anonymized_data[field])
            elif field == 'email':
                anonymized_data[field] = anonymize_email(anonymized_data[field])
    return anonymized_data
