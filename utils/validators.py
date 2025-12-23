import re

def is_valid_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

def is_valid_mobile(mobileNumber):
    return mobileNumber.isdigit() and len(mobileNumber) in (10, 12)
