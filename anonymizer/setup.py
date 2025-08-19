from setuptools import setup, find_packages

setup(
    name="anonymizer",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "Faker",
    ],
    author="Jules",
    author_email="",
    description="A simple library to anonymize personal data.",
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    url="https://github.com/example/anonymizer",
)
