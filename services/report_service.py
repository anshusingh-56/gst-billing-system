import os
import csv
import json
import pandas as pd
import matplotlib.pyplot as plt
from database.db_manager import get_connection


def monthly_sales_chart():
    os.makedirs('reports', exist_ok=True)
    with get_connection() as conn:
        df = pd.read_sql_query('SELECT date, total FROM invoices', conn)
    if df.empty:
        print('No sales data yet')
        return

    df.groupby('date')['total'].sum().plot(kind='bar')
    plt.title('Sales Report')
    plt.savefig('reports/monthly_sales.png')
    plt.close()
    print('Saved: reports/monthly_sales.png')


def top_products_chart():
    os.makedirs('reports', exist_ok=True)
    query = (
        'SELECT p.name, SUM(ii.qty) AS sold FROM invoice_items ii '
        'JOIN products p ON ii.product_id = p.id GROUP BY p.name LIMIT 5'
    )
    with get_connection() as conn:
        df = pd.read_sql_query(query, conn)
    if df.empty:
        print('No sales data yet')
        return

    plt.pie(df['sold'], labels=df['name'], autopct='%1.0f%%')
    plt.title('Top Products')
    plt.savefig('reports/top_products.png')
    plt.close()
    print('Saved: reports/top_products.png')


def export_invoices_csv():
    os.makedirs('exports', exist_ok=True)
    with get_connection() as conn:
        rows = conn.execute('SELECT * FROM invoices').fetchall()
    with open('exports/invoices.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Invoice No', 'Customer ID', 'Date', 'Subtotal', 'CGST', 'SGST', 'IGST', 'Total'])
        writer.writerows(rows)
    print('Exported: exports/invoices.csv')


def export_invoices_json():
    os.makedirs('exports', exist_ok=True)
    with get_connection() as conn:
        rows = conn.execute('SELECT * FROM invoices').fetchall()
    with open('exports/invoices.json', 'w') as f:
        json.dump([dict(r) for r in rows], f, indent=4)
    print('Exported: exports/invoices.json')