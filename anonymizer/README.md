# Anonymizer

A simple Python library to anonymize personal data such as names, dates of birth, ages, and emails.

## Installation

To install the library, run the following command:

```bash
pip install .
```

## Usage

Here's how to use the anonymizer library:

```python
import datetime
from anonymizer.anonymizer import anonymize_data

data = {
    "name": "John Doe",
    "email": "john.doe@example.com",
    "date_of_birth": datetime.date(1985, 5, 20),
    "age": 37,
    "address": "123 Main St"
}

fields_to_anonymize = ["name", "email", "date_of_birth", "age"]

anonymized_data = anonymize_data(data, fields_to_anonymize)

print(anonymized_data)
```

This will output something like:

```
{
    'name': 'Christopher Smith',
    'email': 'thomas39@example.net',
    'date_of_birth': datetime.date(1978, 10, 2),
    'age': 55,
    'address': '123 Main St'
}
```
