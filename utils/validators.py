import re
from utils.exceptions import InvalidPhoneError, InvalidGSTINError, InvalidEmailError

def validate_phone(phone):

    if re.match(r'^[6-9]\d{9}$', phone):
        return phone
    else:
       raise InvalidPhoneError("Invalid Phone Number")

def validate_gstin(gstin):

    if re.match(r'^\d{2}[A-Z]{5}\d{4}[A-Z][A-Z\d]Z[A-Z\d]$', gstin):
        return gstin
    else:
       raise InvalidGSTINError("Invalid GSTIN")

def validate_email(email):

    if re.match(r'^[\w.+-]+@[\w-]+\.[\w.]+$', email):
        return email
    else:
       raise InvalidEmailError("Invalid Email Id")