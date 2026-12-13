# from config import COMPANY_NAME
# from database.db_manager import create_tables

# def main():
#     print(f"Welcome to {COMPANY_NAME}")
#     create_tables()

# if __name__ == "__main__":
#     main()


from utils.validators import validate_phone, validate_gstin, validate_email
from utils.exceptions import BillingError

try:
    result = validate_phone("9838436362")
    print("Valid Number: ",result)

except BillingError as e:
    print("Error: ", e)


try:
    result = validate_gstin("23ABCDE1234F1Z5")
    print("Valid GSTIN: ", result)

except BillingError as e:
    print("Error: ", e)


try:
    result = validate_email("anshusingh@gmail.com")
    print("Valid Email: ", result)

except BillingError as e:
    print("Error: ", e)