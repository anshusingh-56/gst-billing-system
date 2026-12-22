from config import DB_NAME
import sqlite3
from contextlib import contextmanager

@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row

    try:
        yield conn
        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


def create_tables():
    with get_connection() as conn:
        conn.executescript('''

        CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT UNIQUE NOT NULL,
        email TEXT,
        gstin TEXT,
        state TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        hsn_code TEXT,
        price REAL NOT NULL,
        gst_rate INTEGER NOT NULL,
        stock INTEGER NOT NULL
        );

        CREATE TABLE IF NOT EXISTS invoices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        invoice_no TEXT UNIQUE NOT NULL,
        customer_id INTEGER NOT NULL,
        date TEXT NOT NULL,
        subtotal REAL,
        cgst REAL,
        sgst REAL,
        igst REAL,
        total REAL,
        FOREIGN KEY (customer_id) REFERENCES customers(id)
        );

        CREATE TABLE IF NOT EXISTS invoice_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        invoice_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        qty INTEGER NOT NULL,
        price REAL NOT NULL,
        gst_amount REAL NOT NULL,
        FOREIGN KEY (invoice_id) REFERENCES invoices(id),
        FOREIGN KEY (product_id) REFERENCES products(id)
        );
        ''')

# ==================== PRODUCTS ====================

def add_product(p):
    with get_connection() as conn:
        conn.execute(
            'INSERT INTO products (name, hsn_code, price, gst_rate, stock) '
            'VALUES (?, ?, ?, ?, ?)',
            (p.name, p.hsn_code, p.price, p.gst_rate, p.stock)
        )

def get_all_products():
    with get_connection() as conn:
        return conn.execute('SELECT * FROM products').fetchall()

def get_product(product_id):
    with get_connection() as conn:
        return conn.execute(
            'SELECT * FROM products WHERE id = ?',(product_id,)).fetchone()

def update_product(product_id,price,stock):
    with get_connection() as conn:
        conn.execute(
        'UPDATE products SET price = ?, stock = ? WHERE id  = ?',(price, stock, product_id)
        )

def delete_product(product_id):
    with get_connection() as conn:
        conn.execute(
            'DELETE FROM products WHERE id = ?',(product_id,)
        )

def get_low_stock_products(limit):
    with get_connection() as conn:
        return conn.execute(
            'SELECT * FROM products WHERE stock <= ?',
            (limit,)
        ).fetchall()

# ==================== CUSTOMERS ====================

def add_customer(c):
    with get_connection() as conn:
        conn.execute(
            'INSERT INTO customers (name, phone, email, gstin, state) '
            'VALUES (?, ?, ?, ?, ?)',
            (c.name, c.phone, c.email, c.gstin, c.state)
        )


def find_customer_by_phone(phone):
    with get_connection() as conn:
        return conn.execute(
            'SELECT * FROM customers WHERE phone = ?',
            (phone,)
        ).fetchone()


def get_all_customers():
    with get_connection() as conn:
        return conn.execute('SELECT * FROM customers').fetchall()


# ==================== INVOICES ====================

def get_all_invoices():
    with get_connection() as conn:
        return conn.execute(
            'SELECT i.invoice_no, c.name, i.date, i.total '
            'FROM invoices i JOIN customers c ON i.customer_id = c.id '
            'ORDER BY i.id DESC'
        ).fetchall()


def get_invoice_count():
    with get_connection() as conn:
        return conn.execute('SELECT COUNT(*) FROM invoices').fetchone()[0]


def save_invoice(inv, customer_id):
    with get_connection() as conn:
        cursor = conn.execute(
            'INSERT INTO invoices (invoice_no, customer_id, date, subtotal, cgst, sgst, igst, total) '
            'VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
            (inv.invoice_no, customer_id, inv.date, inv.subtotal, inv.cgst, inv.sgst, inv.igst, inv.total)
        )
        invoice_id = cursor.lastrowid

        for item in inv.items:
            conn.execute(
                'INSERT INTO invoice_items (invoice_id, product_id, qty, price, gst_amount) '
                'VALUES (?, ?, ?, ?, ?)',
                (invoice_id, item['product_id'], item['qty'], item['price'], item['gst_amount'])
            )
            conn.execute(
                'UPDATE products SET stock = stock - ? WHERE id = ?',
                (item['qty'], item['product_id'])
            )