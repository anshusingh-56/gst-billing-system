from database import db_manager as db
from models.customer import Customer
from utils.validators import is_valid_phone


def show_customers(rows):
    if not rows:
        print('No customers found')
        return
    for r in rows:
        print(f'ID: {r[0]} | {r[1]} | {r[2]} | {r[5]}')


def add_customer_flow():
    name = input('Name: ').strip()
    phone = input('Phone (10 digits): ').strip()

    if not is_valid_phone(phone):
        print('Invalid phone number')
        return
    if db.find_customer_by_phone(phone):
        print('Phone already exists')
        return

    email = input('Email (optional): ').strip()
    gstin = input('GSTIN (optional): ').strip().upper()
    state = input('State: ').strip()

    db.add_customer(Customer(name, phone, state, email, gstin))
    print('Customer added')


def customer_menu():
    while True:
        print('\n1. Add  2. View All  3. Search  4. Back')
        choice = input('Choice: ').strip()

        if choice == '1':
            add_customer_flow()
        elif choice == '2':
            show_customers(db.get_all_customers())
        elif choice == '3':
            row = db.find_customer_by_phone(input('Phone: ').strip())
            if row:
                show_customers([row])
            else:
                print('Not found')
        elif choice == '4':
            break
        else:
            print('Invalid choice')