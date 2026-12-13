class BillingError(Exception):
    pass

class InvalidGSTINError(BillingError):
    pass

class InvalidPhoneError(BillingError):
    pass

class InvalidEmailError(BillingError):
    pass

class OutOfStockError(BillingError):
    pass

class AuthenticationError(BillingError):
    pass

class NotFoundError(BillingError):
    pass

