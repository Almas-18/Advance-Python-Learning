from datetime import datetime

def validate_age(age):
    if age < 0 or age > 120:
        raise ValueError("Invalid Age")


def validate_date(date_str):
    try:
        datetime.strptime(date_str.strip(), "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format")