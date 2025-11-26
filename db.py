import sqlite3

# CONNECT TO DATABASE

def get_connection():
    conn = sqlite3.connect("app.db")
    return conn

# CREATE TABLES

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT UNIQUE,
            password TEXT,
            role TEXT,
            phone TEXT,
            city TEXT,
            country TEXT
        )
    """)

    conn.commit()
    conn.close()

# ADD USER

def add_user(name, email, password, role, phone, city, country):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO users (name, email, password, role, phone, city, country)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (name, email, password, role, phone, city, country))
        conn.commit()
        success = True
    except:
        success = False

    conn.close()
    return success

# VERIFY USER (LOGIN)

def verify_user(email, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
    user = cursor.fetchone()

    conn.close()
    return user

# LISTING USERS

def get_all_users():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users ORDER BY id")
    users = cursor.fetchall()

    conn.close()
    return users

# SEARCHING USERS

def search_users(keyword):
    conn = get_connection()
    cursor = conn.cursor()

    keyword = f"%{keyword}%"

    cursor.execute("""
        SELECT id, name, email FROM users
        WHERE name LIKE ? OR email LIKE ?
        ORDER BY id
    """, (keyword, keyword))

    users = cursor.fetchall()
    conn.close()
    return users

