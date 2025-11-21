import sqlite3
import os
from datetime import datetime

def find_database():
    possible_paths = [
        os.path.join(os.path.dirname(__file__), 'afri-play.db'),
        os.path.join(os.path.dirname(__file__), 'instance', 'afri-play.db'),
        'afri-play.db',
        os.path.join(os.path.dirname(os.path.dirname(__file__)), 'afri-play.db')
    ]

    for path in possible_paths:
        abs_path = os.path.abspath(path)
        if os.path.exists(abs_path):
            print(f"Found database at: {abs_path}")
            return abs_path

    print("Searching in current directory:", os.getcwd())
    print("Possible database locations checked:")
    for path in possible_paths:
        print(f"- {os.path.abspath(path)} (not found)")
    return None


def format_datetime(dt_str):
    if dt_str:
        try:
            dt = datetime.strptime(dt_str, '%Y-%m-%d %H:%M:%S.%f')
            return dt.strftime('%Y-%m-%d %H:%M:%S')
        except:
            return dt_str
    return None


def export_users(db_path=None):
    
    if db_path is None:
        db_path = find_database()
    if not db_path or not os.path.exists(db_path):
        raise FileNotFoundError(f"Database file not found: {db_path}")

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='user'")
    if not cursor.fetchone():
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [t[0] for t in cursor.fetchall()]
        raise RuntimeError(f"No 'user' table found in database: {db_path}. Available tables: {tables}")

    cursor.execute('SELECT id, email, created_at FROM user')
    users = [dict(user) for user in cursor.fetchall()]

    formatted_users = []
    for user in users:
        formatted_users.append({
            "id": user['id'],
            "email": user['email'],
            "created_at": format_datetime(user.get('created_at'))
        })

    print(f"Total users found: {len(formatted_users)}")

    conn.close()
    return formatted_users


if __name__ == '__main__':
    try:
        export_users()
    except Exception as e:
        print("Error exporting users:", e)
        raise
