from config import COMPANY_NAME
from database.db_manager import create_tables
from services.auth_service import create_default_users, login, logout, current_user
from services.product_service import product_menu, low_stock_alert
from services.customer_service import customer_menu
from services.invoice_service import create_invoice, view_invoices
from services.report_service import (
    monthly_sales_chart,
    top_products_chart,
    export_invoices_csv,
    export_invoices_json
)


def main():
    create_tables()
    create_default_users()
    print(f'Welcome to {COMPANY_NAME}')

    if not login():
        print('Login failed. Exiting.')
        return

    while current_user['username']:
        print('\n1. Products  2. Customers  3. Create Invoice  4. View Invoices')
        print('5. Charts    6. Export     7. Low Stock       8. Logout')
        choice = input('Choice: ')

        if choice == '1':
            product_menu()
        elif choice == '2':
            customer_menu()
        elif choice == '3':
            create_invoice()
        elif choice == '4':
            view_invoices()
        elif choice == '5':
            monthly_sales_chart()
            top_products_chart()
        elif choice == '6':
            export_invoices_csv()
            export_invoices_json()
        elif choice == '7':
            low_stock_alert()
        elif choice == '8':
            logout()
        else:
            print('Invalid choice')

    print('Goodbye!')


if __name__ == '__main__':
    main()