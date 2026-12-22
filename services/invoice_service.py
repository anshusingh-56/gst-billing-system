from datetime import datetime
from config import COMPANY_STATE
from database import db_manager as db
from models.invoice import Invoice
from services.product_service import show_products


def create_invoice():
    phone = input('Customer phone: ').strip()
    customer = db.find_customer_by_phone(phone)
    if not customer:
        print('Customer not found. Add customer first.')
        return None

    print(f"Customer: {customer['name']} ({customer['state']})")
    show_products(db.get_all_products())

    items = []
    subtotal = 0
    total_gst = 0

    while True:
        pid = int(input('\nProduct ID (0 to finish): '))
        if pid == 0:
            break

        product = db.get_product(pid)
        if not product:
            print('Product not found')
            continue

        qty = int(input('Quantity: '))
        if qty <= 0 or qty > product['stock']:
            print(f"Available stock: {product['stock']}")
            continue

        amount = product['price'] * qty
        gst = round(amount * product['gst_rate'] / 100, 2)

        subtotal += amount
        total_gst += gst

        items.append({
            'product_id': product['id'],
            'name': product['name'],
            'hsn': product['hsn_code'],
            'price': product['price'],
            'gst_rate': product['gst_rate'],
            'qty': qty,
            'gst_amount': gst
        })
        print(f"Added: {product['name']} x {qty} = Rs {amount:.2f}")

    if not items:
        print('No items added.')
        return None

    if customer['state'].strip().lower() == COMPANY_STATE.strip().lower():
        cgst = round(total_gst / 2, 2)
        sgst = round(total_gst - cgst, 2)
        igst = 0.0
    else:
        cgst, sgst, igst = 0.0, 0.0, round(total_gst, 2)

    total = round(subtotal + total_gst, 2)
    date = datetime.now().strftime('%Y-%m-%d')
    count = db.get_invoice_count() + 1
    invoice_no = f'INV-{datetime.now().year}-{count:04d}'

    inv = Invoice(invoice_no, customer, date, items, subtotal, cgst, sgst, igst, total)
    db.save_invoice(inv, customer['id'])

    print(f'\n--- {invoice_no} ---')
    print(f'Subtotal: Rs {subtotal:.2f}')
    print(f'CGST: Rs {cgst:.2f} | SGST: Rs {sgst:.2f} | IGST: Rs {igst:.2f}')
    print(f'TOTAL: Rs {total:.2f}')
    return inv


def view_invoices():
    rows = db.get_all_invoices()
    if not rows:
        print('No invoices found')
        return
    for r in rows:
        print(f'{r[0]} | {r[1]} | {r[2]} | Rs {r[3]:.2f}')