import re

def validate_name(name):
    """Validate that name contains only letters"""
    return bool(re.match(r'^[a-zA-Z\s]+$', name))

def validate_email(email):
    """Validate email format with domain requirements"""
    pattern = r'^[a-zA-Z0-9]+@[a-zA-Z]+\.[a-zA-Z]+(\.[a-zA-Z]+)?$'
    return bool(re.match(pattern, email))

def validate_password(password):
    """Validate password length between 5 and 10 characters"""
    return 5 <= len(password) <= 10