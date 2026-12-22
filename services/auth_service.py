import hashlib
from database.db_manager import get_connection

current_user = {'username': None, 'role': None}


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def create_default_users():
    with get_connection() as conn:
        count = conn.execute('SELECT COUNT(*) FROM users').fetchone()[0]
        if count == 0:
            conn.execute(
                'INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)',
                ('admin', hash_password('admin123'), 'admin')
            )
            conn.execute(
                'INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)',
                ('cashier', hash_password('cash123'), 'cashier')
            )


def login():
    username = input('Username: ')
    password = input('Password: ')

    with get_connection() as conn:
        row = conn.execute(
            'SELECT * FROM users WHERE username = ?', (username,)
        ).fetchone()

    if row and row['password_hash'] == hash_password(password):
        current_user['username'] = username
        current_user['role'] = row['role']
        print(f'Welcome, {username}!')
        return True

    print('Wrong username or password')
    return False


def logout():
    current_user['username'] = None
    current_user['role'] = None