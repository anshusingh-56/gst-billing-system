from config import GST_SLABS, LOW_STOCK_LIMIT
from database import db_manager as db
from models.product import Product
from services.auth_service import current_user


def show_products(rows):
    if not rows:
        print('No products found')
        return
    for r in rows:
        print(f'ID: {r[0]} | {r[1]} | HSN: {r[2]} | Rs {r[3]} | GST: {r[4]}% | Stock: {r[5]}')


def add_product_flow():
    name = input('Product name: ').strip()
    hsn = input('HSN code: ').strip()
    price = float(input('Price: '))
    gst_rate = int(input(f'GST rate {GST_SLABS}: '))

    if gst_rate not in GST_SLABS:
        print('Invalid GST slab')
        return

    stock = int(input('Stock: '))
    db.add_product(Product(name, hsn, price, gst_rate, stock))
    print('Product added')


def low_stock_alert():
    rows = db.get_low_stock_products(LOW_STOCK_LIMIT)
    if rows:
        print('LOW STOCK ALERT')
        show_products(rows)
    else:
        print('All stocks are fine')


def product_menu():
    while True:
        print('\n1. Add  2. View  3. Update  4. Delete  5. Back')
        choice = input('Choice: ').strip()
        try:
            if choice == '1':
                add_product_flow()
            elif choice == '2':
                show_products(db.get_all_products())
            elif choice == '3':
                pid = int(input('Product ID: '))
                price = float(input('New price: '))
                stock = int(input('New stock: '))
                db.update_product(pid, price, stock)
                print('Updated')
            elif choice == '4':
                if current_user['role'] != 'admin':
                    print('Only admin can delete products')
                else:
                    db.delete_product(int(input('Product ID: ')))
                    print('Deleted')
            elif choice == '5':
                break
            else:
                print('Invalid choice')
        except ValueError:
            print('Please enter valid numbers')